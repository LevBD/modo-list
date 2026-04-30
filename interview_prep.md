# Підготовка до співбесіди — Middle Frontend Developer (Angular)

> Вакансія: Middle Frontend Developer (Angular 20+, Signals, RxJS, REST API, Angular Material, ngx-translate, SignalR/WebSocket, SSR, Payment integrations)

---

## Зміст

1. [Angular Core](#1-angular-core)
2. [Angular Signals](#2-angular-signals)
3. [RxJS](#3-rxjs)
4. [TypeScript](#4-typescript)
5. [Reactive Forms](#5-reactive-forms)
6. [REST API та HTTP](#6-rest-api-та-http)
7. [Продуктивність та оптимізація](#7-продуктивність-та-оптимізація)
8. [Angular Material та UI](#8-angular-material-та-ui)
9. [i18n (ngx-translate)](#9-i18n-ngx-translate)
10. [Real-time (WebSocket / SignalR)](#10-real-time-websocket--signalr)
11. [SSR (Angular Universal)](#11-ssr-angular-universal)
12. [Legacy код та рефакторинг](#12-legacy-код-та-рефакторинг)
13. [Git та командна робота](#13-git-та-командна-робота)
14. [Soft Skills та ситуаційні питання](#14-soft-skills-та-ситуаційні-питання)
15. [Питання кандидата до компанії](#15-питання-кандидата-до-компанії)

---

## 1. Angular Core

**Базові концепції:**

- Що таке Angular і в чому його відмінність від React / Vue?
- Поясни різницю між `Component`, `Directive` і `Pipe`. Коли що використовувати?
- Що таке `NgModule`? Навіщо він потрібен і чи є альтернативи?
- Що таке `standalone components`? Як вони відрізняються від модульного підходу?
- Поясни lifecycle hooks: `ngOnInit`, `ngOnChanges`, `ngOnDestroy`, `ngAfterViewInit` — коли кожен із них викликається?
- Що таке `ChangeDetection`? Які є стратегії і чим вони відрізняються?
- Що таке `ViewEncapsulation`? Які є режими?
- Що таке `ContentProjection` (`ng-content`)? Наведи приклад використання.
- Чим відрізняються `@Input()` і `@Output()`? Як передавати дані між компонентами?
- Що таке `DI (Dependency Injection)` в Angular? Як реєструвати сервіси: `root`, `module`, `component`?
- Що таке `providedIn: 'root'`? Коли варто обмежити область видимості сервісу?
- Що таке `InjectionToken` і навіщо він потрібен?
- Чим відрізняється `@ViewChild` від `@ContentChild`?
- Що таке `lazy loading` модулів / маршрутів? Як налаштувати?
- Поясни роботу `Angular Router`: `RouterModule`, `RouterLink`, `ActivatedRoute`, `Guards`, `Resolvers`.
- Що таке `Guard` в Angular? Які є типи? Коли який використовувати?
- Що таке `Resolver`? Навіщо використовується?
- Що таке `Angular Interceptor`? Навіщо він потрібен? Наведи приклад.
- Що таке `modern template syntax` в Angular 17+? (control flow: `@if`, `@for`, `@switch`)

---

## 2. Angular Signals

- Що таке `Signals` в Angular? Яка основна ідея?
- Чим `signal()` відрізняється від звичайної змінної?
- Що таке `computed()`? Коли його використовувати?
- Що таке `effect()`? Які є ризики при його використанні?
- Що таке `toSignal()` і `toObservable()`? Навіщо вони потрібні?
- Як `Signals` впливають на `Change Detection`? Чим відрізняються від `Zone.js`?
- У чому різниця між `Signals` і `BehaviorSubject`?
- Коли варто обрати `Signals`, а коли `RxJS`?
- Що таке `signal-based inputs` (`input()` замість `@Input()`)?
- Що таке `linkedSignal()`? Коли використовується?
- Що таке `resource()` API в Angular 19+?

---

## 3. RxJS

- Що таке `Observable`? Чим відрізняється від `Promise`?
- Що таке `Subject`, `BehaviorSubject`, `ReplaySubject`, `AsyncSubject`? Коли який використовувати?
- Поясни різницю між `switchMap`, `mergeMap`, `concatMap`, `exhaustMap`.
- Що таке `takeUntilDestroyed()`? Навіщо він потрібен? Чим кращий за попередні підходи?
- Як уникнути memory leaks у RxJS? Назви кілька способів.
- Що таке `catchError`? Як правильно обробляти помилки в потоках?
- Що таке `retry` і `retryWhen`? Коли застосовувати?
- Що таке `combineLatest`, `forkJoin`, `zip`? Чим вони відрізняються?
- Що таке `debounceTime` і `throttleTime`? Наведи практичний приклад (наприклад, пошукове поле).
- Що таке `shareReplay`? Навіщо використовується?
- Що таке `pipe()`? Як він працює?
- Поясни `cold` vs `hot` Observable.

---

## 4. TypeScript

- Що таке `interface` і `type`? Коли що використовувати?
- Що таке `generic types`? Наведи приклад.
- Що таке `union` і `intersection` типи?
- Що таке `Partial<T>`, `Required<T>`, `Readonly<T>`, `Pick<T>`, `Omit<T>`? Наведи приклади.
- Що таке `unknown` vs `any`? Коли що краще використовувати?
- Що таке `type guards`? Як реалізувати кастомний type guard?
- Що таке `decorators` в TypeScript? Як вони працюють?
- Що таке `enums`? Які є типи (numeric, string)? Які є альтернативи?
- Що таке `readonly` і `const`? У чому різниця?
- Що таке `strict mode` у TypeScript? Що він вмикає?

---

## 5. Reactive Forms

- Чим `Reactive Forms` відрізняються від `Template-driven Forms`?
- Що таке `FormGroup`, `FormControl`, `FormArray`?
- Як реалізувати кастомний валідатор (синхронний і асинхронний)?
- Як передати кастомний валідатор у вигляді окремого класу?
- Що таке `updateOn: 'blur' | 'submit'`? Навіщо використовується?
- Як відстежувати зміни форми через `valueChanges` і `statusChanges`?
- Як реалізувати крос-польовий валідатор (наприклад, перевірка двох паролів)?
- Як динамічно додавати / видаляти поля у `FormArray`?
- Що таке `ControlValueAccessor`? Навіщо він потрібен?

> **Твій кейс:** Готуйся розповісти про валідатор контрольної суми SIM-карти за алгоритмом Luhn — як реалізовував, яка структура, як тестував логіку.

---

## 6. REST API та HTTP

- Як використовувати `HttpClient` в Angular?
- Що таке `HttpInterceptor`? Які типові задачі він вирішує (токени, логування, помилки)?
- Як реалізувати retry-логіку при помилці запиту?
- Як відміняти HTTP-запити (`takeUntil`, `switchMap`)?
- Що таке `CORS`? Як вирішується на frontend?
- Як обробляти глобальні помилки (404, 401, 500)?
- Що таке `optimistic update`? Як реалізувати?
- Як організувати кешування відповідей на рівні клієнта?

> **Твій кейс:** Готуйся розповісти про централізацію API-логіки в root-сервісах і усунення дублювання запитів у feature-модулях.

---

## 7. Продуктивність та оптимізація

- Що таке `OnPush` change detection? Коли і навіщо використовується?
- Що таке `trackBy` у `*ngFor` / `@for`? Чому важливо?
- Що таке `lazy loading`? Як впливає на початкове завантаження?
- Що таке `tree-shaking`? Як Angular оптимізує bundle?
- Що таке `preloading strategies` для lazy routes? (`PreloadAllModules`, кастомна стратегія)
- Як зменшити кількість re-renders?
- Що таке `memoization`? Де застосовується в Angular?
- Як профілювати Angular-застосунок у Chrome DevTools?
- Що таке `Zone.js`? Яка його роль і чи можна від нього відмовитись?

---

## 8. Angular Material та UI

- Що таке Angular Material? Яка основна ідея CDK?
- Як кастомізувати тему Angular Material?
- Що таке `MatDialog`? Як передати дані в діалог і отримати результат?
- Що таке `MatTable` з `DataSource`? Як реалізувати сортування, пагінацію, фільтрацію?
- Як реалізувати кастомний компонент, сумісний з Angular Material формами (`ControlValueAccessor`)?
- Що таке `Overlay` в Angular CDK?
- Як реалізувати адаптивний layout за допомогою Angular Flex Layout або CSS Grid/Flexbox?

---

## 9. i18n (ngx-translate)

- Як налаштувати `ngx-translate` в Angular-проєкті?
- Як динамічно змінювати мову без перезавантаження?
- Як використовувати `TranslatePipe` і `TranslateService`?
- Як передавати параметри в переклади (інтерполяція)?
- У чому різниця між `ngx-translate` і вбудованим Angular i18n?
- Як організувати JSON-файли перекладів у великому проєкті?

---

## 10. Real-time (WebSocket / SignalR)

> Ця тема — зона росту. Вивчи основи перед співбесідою.

- Що таке WebSocket? Чим відрізняється від HTTP?
- Як підключити WebSocket у Angular? Який lifecycle підключення?
- Що таке `RxJS webSocket()`? Як його використовувати?
- Що таке SignalR? Як він відрізняється від чистого WebSocket?
- Як обробляти reconnect при розриві з'єднання?
- Як відписатись від WebSocket при знищенні компонента?

**Мінімальний приклад для вивчення:**
```typescript
import { webSocket } from 'rxjs/webSocket';

const socket$ = webSocket('wss://example.com/hub');
socket$.subscribe(msg => console.log(msg));
socket$.next({ type: 'ping' });
```

---

## 11. SSR (Angular Universal)

> Ця тема — зона росту. Вивчи основи перед співбесідою.

- Що таке SSR? Які переваги над CSR?
- Що таке `Angular Universal`? Як він реалізує SSR?
- Що таке `hydration` в Angular 17+?
- Які проблеми виникають при SSR (browser-specific APIs: `window`, `document`, `localStorage`)?
- Як перевірити, чи код виконується на сервері або в браузері (`isPlatformBrowser`)?
- Що таке `TransferState`? Навіщо він потрібен?

---

## 12. Legacy код та рефакторинг

- Як підходити до рефакторингу великого legacy-модуля без ризику зламати функціонал?
- Як мігрувати з `NgModule`-підходу на `standalone components`?
- Як поступово впроваджувати `Signals` у проєкт, який використовує `RxJS`?
- Як визначити пріоритет задач рефакторингу в умовах продуктової розробки?

> **Твій кейс:** Готуйся розповісти конкретний приклад — як спрощував структуру модулів, що це дало, як перевіряв, що нічого не зламав.

---

## 13. Git та командна робота

- Що таке `Git Flow`? Опиши основні гілки та правила роботи з ними.
- Чим `merge` відрізняється від `rebase`? Коли що використовувати?
- Що таке `cherry-pick`? Коли це корисно?
- Як вирішувати конфлікти при злитті?
- Що перевіряєш на `code review`? Що для тебе є red flag у чужому коді?
- Як організований процес здачі задач у твоєму поточному проєкті (Agile/Scrum)?

---

## 14. Soft Skills та ситуаційні питання

- Розкажи про себе та свій досвід (2–3 хв, структуровано).
- Чому хочеш змінити роботу?
- Розкажи про найскладнішу технічну задачу, яку вирішував. Як підходив до неї?
- Як ти поводишся, якщо не розумієш вимогу від BA або дизайнера?
- Що робиш, якщо дедлайн горить, а задача виявилась складнішою, ніж очікувалось?
- Як реагуєш на критику коду на code review?
- Розкажи про ситуацію, коли ти не погоджувався з рішенням команди. Як вирішили?
- Як оцінюєш задачі? Що робиш, якщо оцінка виявилась невірною?
- Як ти навчаєшся: чи читаєш документацію, блоги, дивишся відео, пишеш pet-проєкти?

---

## 15. Питання кандидата до компанії

> Обов'язково задай 3–5 питань — це показує зрілість і зацікавленість.

- Яка поточна версія Angular у проєкті? Чи є плани міграції на 20+?
- Як організований процес code review? Є обов'язкові апрувери?
- Яка команда frontend: скільки людей, як розподілені обов'язки?
- Чи є технічний борг? Як компанія підходить до його вирішення?
- Які інструменти використовуєте для CI/CD?
- Як виглядає процес онбордингу нового розробника?
- Що для вас означає "Middle" в контексті цієї ролі — які очікування за перші 3 місяці?

---

## Швидкі нагадування перед співбесідою

| Тема | Статус | Нотатка |
|---|---|---|
| Angular Signals | ⚠️ Вивчити детальніше | `signal`, `computed`, `effect`, `toSignal` |
| WebSocket / SignalR | ⚠️ Вивчити основи | RxJS `webSocket()`, reconnect |
| SSR / Angular Universal | ⚠️ Вивчити основи | `isPlatformBrowser`, `TransferState` |
| Reactive Forms / Luhn | ✅ Готовий | Розповісти кейс |
| RxJS operators | ✅ Готовий | `switchMap`, `takeUntilDestroyed`, `catchError` |
| REST API / централізація | ✅ Готовий | Розповісти кейс із root-сервісами |
| OnPush / lazy loading | ✅ Готовий | Назвати і пояснити |
| Legacy рефакторинг | ✅ Готовий | Розповісти кейс |
| Git Flow / code review | ✅ Готовий | Описати процес |
