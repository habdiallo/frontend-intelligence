---
name: design-system-intelligence
description: Select and reconcile design-system practices for UI architecture, tokens, components, themes, adaptive layouts and governance; use when designing or auditing a reusable system.
---
# Design System Intelligence
First inspect existing brand, components, licenses, tokens, platform, constraints and user tasks. Select one primary design direction; choose practices independently of visual style. Do not mix libraries by default.
Read only relevant references: [Material 3](references/material.md), [Carbon](references/carbon.md), [Atlassian](references/atlassian.md), [Spectrum](references/spectrum.md), [Fluent 2](references/fluent.md), [Primer](references/primer.md), [Ant Design](references/ant.md), [shadcn/ui](references/shadcn.md).
For native mobile and React Native, draw inspiration as needed from [gluestack Patterns](https://gluestack.io/patterns), [NativeBase](https://docs.nativebase.io/), [React Native Paper](https://reactnativepaper.com/), [Wix React Native UI Lib](https://wix.github.io/react-native-ui-lib/), [UI Kitten](https://akveo.github.io/react-native-ui-kitten/) and its [Storybook](https://akveo.github.io/react-native-ui-kitten/storybook).
For additional mobile inspiration, explore [Mobbin](https://mobbin.com/), [Expo UI](https://docs.expo.dev/versions/latest/sdk/ui/) and [ODK Collect](https://docs.getodk.org/collect-filling-forms/).
For competing focus and selection states, delayed responses or interrupted motion, consult the [interaction scenarios](../../knowledge/design-excellence/interaction-and-continuity.md#scénarios-croisés) and [source limits](../../knowledge/design-excellence/reference-products.md). Map combinations to existing token roles before introducing a variant.
For each selected practice record source, local adaptation, rationale, owner, test and exception. Existing working system wins unless a demonstrated gap warrants change. Use profiles as heuristics, not mandatory stacks. Do not copy upstream assets or code without checking license. For structural changes use ADR and migration. Check lifecycle, token graph, interaction contract and theme states. Never assert full accessibility from automated checks.

## Token Integrity
Own typed primitive/semantic/component graph, existing-name mappings, core roles, paired theme overrides, contrast pairs, approved asset metadata, protected migrations and exceptions.
See [token integrity protocol](references/token-integrity.md).
