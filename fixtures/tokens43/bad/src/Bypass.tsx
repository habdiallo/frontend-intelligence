export function Bypass({ arbitraryStyle, dynamicClass, active }: any) {
  return <div className={active ? 'bg-[#123456] p-4 font-bold text-[13px]' : 'fi-label'}>
    <span style={{ fontSize: 13, fontWeight: 700, color: 'oklch(55% 0.1 40)' }}>Raw</span>
    <svg fill="#fff" strokeWidth={2} />
    <span style={arbitraryStyle} className={dynamicClass}>Unknown</span>
  </div>;
}
