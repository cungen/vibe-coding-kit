# Example: Finding a Cross-Platform React Framework for macOS and Web with Backend RPC

This example demonstrates the complete workflow for finding a framework that uses React to develop macOS software and web applications with backend-as-a-service and RPC communication.

## User Request
> "Is there some framework that can use React to develop macOS software and web for both, like build twice one for pc and one for web, maybe start a backend as a service and both client software and web using RPC or something to communicate to the server?"

## Clarification Questions Asked

To better understand requirements, we asked:
1. **Backend Language Preference**: JavaScript/Node.js (user selected)
2. **Use Case**: Production app (user selected)
3. **Native Features Needed**: Basic desktop UI (no deep macOS system APIs)

**Parsed Requirements**:
- Primary need: React-based development for macOS desktop and web
- Architecture: Two client builds (desktop + web) sharing code
- Backend: Service-based architecture with RPC communication
- Language: JavaScript/Node.js backend preferred
- Production readiness: Stable, well-documented solution
- Desktop features: Basic windowing, menus (not deep system APIs)

**Identified Domains**:
1. React desktop frameworks (Electron, Tauri, React Native desktop)
2. Cross-platform React development
3. React Native Web for code sharing
4. Backend RPC communication patterns

## Step 2: Topic Generation

**Generated Topics**:
1. `electron-react` - Electron + React combination
2. `tauri-react` - Tauri + React combination
3. `react-native-desktop` - React Native for desktop platforms
4. `react-desktop` - General React desktop frameworks
5. `react-native-web` - React Native components on web
6. `cross-platform-react` - General cross-platform React
7. `expo-electron` - Expo + Electron integration

**Topic URLs**:
- https://github.com/topics/electron-react
- https://github.com/topics/tauri-react
- https://github.com/topics/react-native-desktop
- https://github.com/topics/react-desktop
- https://github.com/topics/react-native-web
- https://github.com/topics/cross-platform-react
- https://github.com/topics/expo-electron

## Step 3: Topic Validation

**Checking Topic Existence**:
- `electron-react`: ✅ Exists (90+ repositories)
- `tauri-react`: ✅ Exists (9 repositories)
- `react-native-desktop`: ✅ Exists (2 repositories)
- `react-desktop`: ✅ Exists (9 repositories)
- `react-native-web`: ✅ Exists (487+ repositories)
- `cross-platform-react`: ❌ Not found (no public repositories)
- `expo-electron`: ❌ Not found (no public repositories)

**Selected Topics for Search**:
1. `electron-react` (most established)
2. `tauri-react` (modern alternative)
3. `react-native-web` (code sharing solution)
4. `react-desktop` (general category)

## Step 4: Repository Extraction

**From `electron-react` topic (top relevant)**:
1. Various boilerplates and templates (electrate, electron-react-tailwind-template, etc.)
2. Real applications: Unsplash Wallpapers, Manta invoicing app
3. Most are simple templates rather than complete frameworks

**From `tauri-react` topic**:
1. Several templates and starter kits
2. Real applications: Krypto password manager, Proxy Checker
3. Tauri itself is the main framework

**From `react-native-web` topic (top repositories)**:
1. `necolas/react-native-web` - Core library (61k+ stars)
2. `tamagui/tamagui` - UI kit with optimizing compiler (11k+ stars)
3. `expo/create-react-native-app` - Expo CLI for cross-platform
4. `devhubapp/devhub` - Production app with 95%+ code sharing (7k+ stars)
5. `mmazzarolo/react-native-universal-monorepo` - Universal monorepo boilerplate

**From `react-desktop` topic**:
1. `nodegui/react-nodegui` - React bindings for NodeGUI
2. Various Electron+React templates

**Key Repositories Identified**:
1. `mmazzarolo/react-native-universal-monorepo` (architecture solution)
2. `devhubapp/devhub` (production example)
3. `tauri-apps/tauri` (desktop framework)
4. `tamagui/tamagui` (UI toolkit)
5. `necolas/react-native-web` (core web compatibility)

## Step 5: README Analysis

### React Native Universal Monorepo (`mmazzarolo/react-native-universal-monorepo`)
**README Highlights**:
- "React Native boilerplate supporting multiple platforms: Android, iOS, macOS, Windows, web, browser extensions, Electron."
- Uses Yarn workspaces to isolate platform configurations while sharing JavaScript app code
- Embraces `nohoist` to allow different React Native versions per platform
- Comprehensive tutorial series available

**Key Features**:
- Supports macOS, Windows, web, browser extensions, Electron from single codebase
- Production-ready architecture patterns
- Gradual update strategy for React Native versions
- Detailed documentation with blog posts

### DevHub (`devhubapp/devhub`)
**README Highlights**:
- "TweetDeck for GitHub - Filter Issues, Activities & Notifications - Web, Mobile & Desktop with 99% code sharing between them"
- Real production app available on App Store, Play Store, Web, and Desktop
- Uses React Native + React Native Web
- 95%+ code sharing across platforms

**Considerations**:
- Complex production codebase (good for reference)
- Demonstrates complete architecture including backend integration

### Tauri (`tauri-apps/tauri`)
**README Highlights**:
- "Framework for building tiny, blazingly fast binaries for all major desktop platforms"
- Backend in Rust, frontend in any HTML/JS/CSS framework
- Small binary sizes, strong security model

**Considerations**:
- Backend is Rust (not Node.js as preferred)
- Web version needs separate build pipeline
- Excellent for lightweight desktop apps

### Tamagui (`tamagui/tamagui`)
**README Highlights**:
- "Style library, design system, composable components, and more for building UIs that share code across React and React Native"
- Optimizing compiler for performance
- Can be used with any React/React Native solution

**Considerations**:
- UI toolkit, not full framework
- Can be combined with other solutions

### React Native Web (`necolas/react-native-web`)
**README Highlights**:
- "Cross-platform React UI packages"
- Core library enabling React Native components on web
- Used by Twitter, Major League Soccer

**Considerations**:
- Needs to be combined with desktop platform solution
- Provides web compatibility layer

## Step 6: Evaluation and Scoring

**Scoring (using evaluation criteria)**:

| Criteria | Weight | React Native Universal Monorepo | DevHub | Tauri+React | Tamagui (toolkit) |
|----------|--------|--------------------------------|--------|-------------|-------------------|
| Relevance | 40% | 38/40 | 35/40 | 30/40 | 25/40 |
| Popularity | 20% | 16/20 | 18/20 | 19/20 | 17/20 |
| Activity | 20% | 18/20 | 17/20 | 20/20 | 19/20 |
| Documentation | 10% | 9/10 | 8/10 | 9/10 | 9/10 |
| Ease of Use | 10% | 8/10 | 7/10 | 7/10 | 8/10 |
| **Total** | **100%** | **89/100** | **85/100** | **85/100** | **78/100** |

**Additional Factors**:
- **Backend compatibility**: React Native solutions work with any Node.js backend
- **RPC support**: All solutions can use standard HTTP/WebSocket or RPC libraries
- **Production readiness**: DevHub is proven in production; monorepo has detailed guides

## Step 7: Recommendation

### Primary Recommendation: React Native Universal Monorepo

**Score**: 89/100
**Best For**: Teams needing macOS + web + potential other platforms from shared codebase

**Why React Native Universal Monorepo?**
1. **Exact architecture match**: Monorepo structure isolates platform configs while sharing app code
2. **Flexible backend**: Works with any Node.js service (your "backend-as-a-service")
3. **RPC ready**: Use standard HTTP/WebSocket or implement custom RPC
4. **Production patterns**: Based on real-world best practices
5. **Future-proof**: Supports Android, iOS, Windows, browser extensions, Electron if needed
6. **Gradual updates**: Different React Native versions per platform via `nohoist`

**Getting Started**:
```bash
# Clone as boilerplate
git clone https://github.com/mmazzarolo/react-native-universal-monorepo.git
cd react-native-universal-monorepo && yarn

# Or follow the tutorial series:
# https://mmazzarolo.com/blog/2021-09-11-running-react-native-everywhere/
```

### Alternatives

1. **DevHub** (85/100)
   - **Pros**: Real production app with 95%+ code sharing, available on all platforms
   - **Cons**: Complex codebase (need to extract patterns), focused on GitHub client
   - **Best for**: Learning from complete production application

2. **Tauri + React** (85/100)
   - **Pros**: Lightweight binaries, strong security, active development
   - **Cons**: Rust backend (not Node.js), separate web build needed
   - **Best for**: Teams comfortable with Rust or maintaining separate backend

3. **Tamagui** (78/100)
   - **Pros**: Optimizing compiler, consistent UI across platforms, can combine with other solutions
   - **Cons**: Not a full framework, learning curve for compiler
   - **Best for**: Teams needing high-performance, consistent UI across platforms

## Step 8: Implementation Strategy

### Architecture Overview
```
project/
├── packages/
│   ├── app/                 # Shared React Native app code
│   ├── web/                 # Web-specific config (React Native Web)
│   ├── desktop-macos/       # macOS-specific config (react-native-macos)
│   └── desktop-electron/    # Electron wrapper (optional)
├── services/
│   └── backend/             # Node.js backend service
└── shared/
    ├── api-client/          # RPC/API client shared by all platforms
    ├── components/          # Shared UI components (consider Tamagui)
    └── utils/               # Shared utilities
```

### RPC Communication Options
1. **tRPC**: TypeScript-first RPC with excellent React integration
2. **GraphQL**: Apollo Client/Server for flexible queries
3. **Custom JSON-RPC**: Simple HTTP/WebSocket implementation
4. **gRPC-web**: High-performance, type-safe RPC

### Key Libraries to Consider
- **RPC**: tRPC, GraphQL (Apollo), or custom JSON-RPC
- **State Management**: Zustand, Redux Toolkit, or React Query
- **UI**: Tamagui, React Native Paper, or custom components
- **Desktop**: react-native-macos, Electron, or Tauri
- **Build Tools**: Metro (mobile), Webpack/Vite (web), Electron Builder/Tauri CLI

### Development Workflow
1. **Shared code in `app/`**: Write React Native components and logic
2. **Platform-specific configs**: Handle native modules, bundling, assets
3. **Backend service**: Node.js with chosen RPC protocol
4. **Build pipelines**: Separate but sharing common configuration

## Step 9: Next Steps

### For New Projects
1. **Start with the monorepo boilerplate** as foundation
2. **Design backend API/RPC interface** before implementing clients
3. **Set up shared UI components** using Tamagui or similar
4. **Configure build pipelines** for web and macOS separately

### For Existing Projects
1. **Evaluate code sharing potential** using React Native Web
2. **Consider incremental adoption** of cross-platform patterns
3. **Plan backend service extraction** if moving to service architecture

### Learning Resources
- React Native Universal Monorepo Tutorial: https://mmazzarolo.com/blog/2021-09-11-running-react-native-everywhere/
- React Native Web Documentation: https://necolas.github.io/react-native-web/docs/
- Tauri Documentation: https://tauri.app/
- Tamagui Documentation: https://tamagui.dev/
- tRPC Documentation: https://trpc.io/

## Summary

This example demonstrates:
1. How to analyze complex requirements involving multiple platforms and architecture patterns
2. How to identify relevant GitHub topics for cross-platform development
3. How to evaluate framework suitability based on backend compatibility and RPC needs
4. How to present architecture recommendations with implementation strategies

The workflow shows that for React-based macOS + web development with backend service architecture, a monorepo approach using React Native with platform-specific configurations provides the most flexible and maintainable solution.