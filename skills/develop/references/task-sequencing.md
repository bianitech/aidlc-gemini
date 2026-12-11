# Task Sequencing Strategy

## 1. Four general strategies

When drafting the Task List in `tasks.md`, choose 1 of the following 4 strategies to decide the order of Task groups:

- **Foundation first** — build the shared interface/data layer before features. Use for new projects, complex architecture.
- **Feature slice** — complete 1 flow end-to-end before expanding to another flow. Use when early validation is needed, MVP.
- **Risk first** — do the uncertain/complex integration parts first. Use when there is an integration or algorithm that is not yet certain.
- **Combined (recommended default)** — build a minimal foundation, then the highest-value feature slice first.

## 2. Suggested Task group order by project type

Backend API (Layered):
  Task 1: Database / Migration
  Task 2: Repository / Data Access
  Task 3: DTOs / Validation
  Task 4: Service / Business Logic
  Task 5: Controller / API Layer
  Task 6: Module Wiring / DI Registration
  Task 7: Tests [OPTIONAL]
  Task 8: Integration / External Services [OPTIONAL]

Frontend SPA (Feature-based):
  Task 1: Types / Interfaces  ← use terms from the product.md Glossary
  Task 2: API Layer           ← API call functions
  Task 3: State / Store       ← Redux slice / Zustand / hook
  Task 4: Components          ← the feature's UI components
  Task 5: Page / Route        ← connect to the router, export index.ts
  Task 6: Tests [OPTIONAL]

SSR Web App (Next.js / Nuxt):
  Task 1: Types / Interfaces
  Task 2: Server-side Logic   ← server/services/
  Task 3: Server Components   ← data fetching
  Task 4: Client Components   ← interactivity
  Task 5: Page / Route        ← app/[route]/page.tsx
  Task 6: API Route / Server Action [OPTIONAL]
  Task 7: Tests [OPTIONAL]

Mobile App — Flutter (Clean Architecture):
  Task 1: Domain Layer        ← Entity, Repository interface, UseCase
  Task 2: Data Layer          ← Model, DataSource, Repository impl
  Task 3: Presentation        ← BLoC/ViewModel, Widgets, Page
  Task 4: DI / Routes         ← register get_it, add routes
  Task 5: Tests [OPTIONAL]

Mobile App — Native (Swift / Kotlin / Java / Objective-C):
  Task 1: Model / Entity
  Task 2: Repository / DataSource
  Task 3: ViewModel / Presenter
  Task 4: View / Screen       ← ViewController / Fragment / Activity
  Task 5: DI / Navigation     ← register DI, add navigation
  Task 6: Tests [OPTIONAL]
