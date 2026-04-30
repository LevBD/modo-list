# AGENTS.md

## Cursor Cloud specific instructions

### Overview

MoDo is a client-side Angular 12 todo application that uses Firebase Realtime Database as its backend. There is no custom backend server — the frontend communicates directly with Firebase REST endpoints.

### Node.js Version

This project requires **Node.js 16** (Angular 12 is not compatible with Node 18+). The environment uses `nvm` with Node 16 set as default.

### Key Commands

| Action | Command |
|--------|---------|
| Install deps | `npm install` |
| Dev server | `npx ng serve` (port 4200) |
| Build (dev) | `npx ng build --configuration=development` |
| Build (prod) | `npx ng build` |
| Unit tests | `npx ng test --no-watch --browsers=ChromeHeadless` |

### Known Issues

- **Pre-existing test failure**: `src/app/app.component.spec.ts` references `app.title` which does not exist on `AppComponent`. This is a bug already in the repository — the test infrastructure (Karma + ChromeHeadless) works correctly.
- **Firebase backend**: The app uses a hardcoded Firebase project (`modo-7e53f`). Task CRUD operations require the Firebase Realtime Database to accept requests. If Firebase auth rules block access (401), the UI still loads and is interactive but tasks cannot be persisted remotely.

### Architecture Notes

- Single Angular project (not a monorepo)
- Uses Angular Material 12 with purple-green theme
- SCSS for styling (BEM methodology)
- State managed via RxJS observables in services
- No authentication layer — Firebase DB access is direct
- `generate_resume.py` at repo root is unrelated to the main product
