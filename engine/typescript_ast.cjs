/* TypeScript syntax-only scanner. No project imports, transpilation or execution. */
const fs=require('node:fs');
let ts; try {ts=require('typescript')} catch {console.error('TypeScript compiler API not installed; set NODE_PATH to a trusted toolchain');process.exit(2)}
const input=JSON.parse(fs.readFileSync(0,'utf8'));
const out=[];
for(const {path,source} of input){
 const sf=ts.createSourceFile(path,source,ts.ScriptTarget.Latest,true, path.endsWith('.tsx')?ts.ScriptKind.TSX:path.endsWith('.jsx')?ts.ScriptKind.JSX:path.endsWith('.js')||path.endsWith('.mjs')||path.endsWith('.cjs')?ts.ScriptKind.JS:ts.ScriptKind.TS);
 const entries=[],imports=[],components=[];
 const line=n=>sf.getLineAndCharacterOfPosition(n.getStart(sf)).line+1;
 const emit=(kind,n,property,value)=>entries.push({kind,line:line(n),property,value});
 const text=n=>n.getText(sf);
 function literals(n){
  if(!n)return null;
  if(ts.isStringLiteralLike(n)||ts.isNumericLiteral(n))return [n.text];
  if(ts.isPrefixUnaryExpression(n)&&n.operator===ts.SyntaxKind.MinusToken&&ts.isNumericLiteral(n.operand))return ['-'+n.operand.text];
  if(ts.isParenthesizedExpression(n)||ts.isAsExpression(n)||ts.isSatisfiesExpression(n)||ts.isNonNullExpression(n))return literals(n.expression);
  if(ts.isConditionalExpression(n)){const a=literals(n.whenTrue),b=literals(n.whenFalse);return a&&b?[...a,...b]:null;}
  if(ts.isBinaryExpression(n)&&n.operatorToken.kind===ts.SyntaxKind.PlusToken){const a=literals(n.left),b=literals(n.right);return a&&b&&a.length*b.length<=32?a.flatMap(x=>b.map(y=>x+y)):null;}
  return null;
 }
 function expr(kind,n,p,x){const vals=literals(x);if(vals)for(const v of vals)emit(kind,n,p,v);else emit('unresolved',n,p,x?text(x):'missing');}
 function classes(n,x){
  if(!x){emit('unresolved',n,'class',text(n));return;}
  const vals=literals(x);if(vals){for(const v of vals)emit('class',n,'class',v);return;}
  if(ts.isCallExpression(x)&&['cn','clsx','classnames','cva','twMerge'].includes(text(x.expression))){for(const a of x.arguments)classes(a,a);return;}
  if(ts.isArrayLiteralExpression(x)){for(const a of x.elements)classes(a,a);return;}
  if(ts.isObjectLiteralExpression(x)){for(const p of x.properties){if(ts.isPropertyAssignment(p)&&(ts.isIdentifier(p.name)||ts.isStringLiteral(p.name)))emit('class',p,'class',p.name.text);else emit('unresolved',p,'class',text(p));}return;}
  if(ts.isBinaryExpression(x)&&x.operatorToken.kind===ts.SyntaxKind.AmpersandAmpersandToken){classes(x.right,x.right);return;}
  if(x.kind===ts.SyntaxKind.FalseKeyword||x.kind===ts.SyntaxKind.NullKeyword)return;
  emit('unresolved',n,'class',text(x));
 }
 function propertyName(n){if(ts.isIdentifier(n)||ts.isStringLiteral(n)||ts.isNumericLiteral(n))return n.text;if(ts.isComputedPropertyName(n)){const v=literals(n.expression);if(v&&v.length===1)return v[0];}return null;}
 function style(n,x){if(!x){emit('unresolved',n,'style',text(n));return;}
   if(ts.isObjectLiteralExpression(x)) {for(const p of x.properties){if(!ts.isPropertyAssignment(p)||propertyName(p.name)===null)emit('unresolved',p,'style',text(p));}return;}
   emit('unresolved',n,'style',text(x));
 }
 function visit(n){
  if(ts.isImportDeclaration(n)&&ts.isStringLiteral(n.moduleSpecifier))imports.push(n.moduleSpecifier.text);
  if(ts.isExportDeclaration(n)&&n.moduleSpecifier&&ts.isStringLiteral(n.moduleSpecifier))imports.push(n.moduleSpecifier.text);
  if((ts.isFunctionDeclaration(n)||ts.isClassDeclaration(n)||ts.isVariableDeclaration(n))&&n.name&&ts.isIdentifier(n.name)&&/^[A-Z]/.test(n.name.text))components.push({name:n.name.text,line:line(n)});
  if(ts.isPropertyAssignment(n)){
    const p=propertyName(n.name);
    if(p===null)emit('unresolved',n,'computed-property',text(n.name));
    else if(['className','class'].includes(p))classes(n,n.initializer);
    else if(p==='style')style(n,n.initializer);
    else {const vals=literals(n.initializer);if(vals)for(const v of vals)emit('property',n,p,v);else emit('dynamic-property',n,p,text(n.initializer));}
  }
  if(ts.isShorthandPropertyAssignment(n))emit('dynamic-property',n,n.name.text,text(n));
  if(ts.isJsxAttribute(n)){
    const p=text(n.name),i=n.initializer,x=i&&ts.isJsxExpression(i)?i.expression:i;
    if(p==='style')style(n,x);else if(p==='className'||p==='class')classes(n,x);
    else if(x){const vals=literals(x);if(vals)for(const v of vals)emit('jsx-property',n,p,v);else emit('dynamic-jsx',n,p,text(x));}
  }
  if(ts.isJsxSpreadAttribute(n))emit('unresolved',n,'jsx-spread',text(n));
  if(ts.isSpreadAssignment(n))emit('unresolved',n,'object-spread',text(n));
  if(ts.isTaggedTemplateExpression(n)){
    const tag=text(n.tag);
    if(/(?:^|\.)(?:css|styled|createGlobalStyle|keyframes|tw)(?:\.|\(|$)/.test(tag)||/^styled[.(]/.test(tag)){
     if(ts.isNoSubstitutionTemplateLiteral(n.template))emit(tag==='tw'?'class':'css',n,tag==='tw'?'class':'css',n.template.text);else emit('unresolved',n,'css-template',text(n));
    }
  }
  // Direct DOM writes, including custom property overrides.
  if(ts.isBinaryExpression(n)&&n.operatorToken.kind===ts.SyntaxKind.EqualsToken&&/\.style(?:\.|\[)/.test(text(n.left))){const m=text(n.left).match(/\.style\.([\w-]+)$/);if(m)expr('property',n,m[1],n.right);else emit('unresolved',n,'dom-style',text(n));}
  if(ts.isCallExpression(n)&&/\.style\.(?:setProperty|removeProperty)$/.test(text(n.expression))){const p=literals(n.arguments[0]);if(p&&p.length===1&&n.arguments[1])expr('property',n,p[0],n.arguments[1]);else emit('unresolved',n,'dom-style',text(n));}
  if(ts.isBinaryExpression(n)&&n.operatorToken.kind===ts.SyntaxKind.EqualsToken&&/\.(?:innerHTML|outerHTML|className|cssText)$/.test(text(n.left)))emit('unresolved',n,'runtime-style',text(n));
  if(ts.isCallExpression(n)&&/\.classList\.(?:add|replace|toggle)$/.test(text(n.expression))) {for(const arg of n.arguments){if(arg.kind!==ts.SyntaxKind.TrueKeyword&&arg.kind!==ts.SyntaxKind.FalseKeyword)classes(arg,arg);}}
  if(ts.isCallExpression(n)&&/\.(?:setAttribute|insertRule|replaceSync)$/.test(text(n.expression))){const p=literals(n.arguments[0]);if(!p||p.some(x=>['style','class','fill','stroke'].includes(x))||/\.(?:insertRule|replaceSync)$/.test(text(n.expression)))emit('unresolved',n,'runtime-style',text(n));}
  ts.forEachChild(n,visit);
 }
 visit(sf);
 for(const d of sf.parseDiagnostics||[])entries.push({kind:'unresolved',line:sf.getLineAndCharacterOfPosition(d.start||0).line+1,property:'parse',value:ts.flattenDiagnosticMessageText(d.messageText,' ')});
 out.push({path,entries,imports:[...new Set(imports)].sort(),components});
}
process.stdout.write(JSON.stringify(out));
