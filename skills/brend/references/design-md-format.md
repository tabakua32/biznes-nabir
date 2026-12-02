# Формат файлу дизайну

Читай на кроці 6 SKILL.md.

## Формат DESIGN.md

DESIGN.md — це самодостатнє текстове подання дизайн-системи. Він описує візуальну ідентичність бренду й продукту, завдяки чому ці стилістичні вибори можна дотримуватись між сесіями дизайну та між різними ШІ-агентами й інструментами.  Як відкритий документ, зрозумілий людині, він слугує живим джерелом правди, яке розуміють і вдосконалюють і люди, і ШІ.

Файл DESIGN.md складається з двох частин: прози в markdown, яку читає людина, і YAML-токенів дизайну, які читає машина. Розділи markdown-тіла дають обґрунтування й настанови з дизайну для людини. У прозі можуть бути описові назви кольорів (наприклад, «Midnight Forest Green»), що відповідають системним назвам токенів (наприклад, `primary`). Нормативні значення — це токени; проза дає контекст, як їх застосовувати.

## Токени дизайну

DESIGN.md може вбудовувати токени дизайну у структурованому форматі. Система, якою ми описуємо токени дизайну, надихнута
[специфікацією Design Token JSON](https://www.designtokens.org/tr/2025.10/format/#abstract). Зокрема ми беремо поняття типізованих груп токенів (кольори, типографіка, відступи) і синтаксис посилань `{path.to.token}` для перехресного посилання на значення.

Ці токени легко перетворювати з `tokens.json`, змінних Figma й тем Tailwind і назад.

Токени дизайну можна вбудувати в `DESIGN.md` двома способами:

1. **YAML Front Matter:** розміщується на початку файлу. Блок front matter має починатися з рядка, що складається рівно з `---`, і закінчуватися рядком, що складається рівно з `---`.
2. **Розсіяні блоки YAML-коду:** розподілені по документу як огороджені блоки коду ` ```yaml `, розміщені в доречному розділі markdown.

Обидва підходи можна поєднувати в одному документі, наприклад, ставлячи метадані документа, як-от `name` і `description`, у front matter, а токени розділів, як-от `colors` і `typography`, в огороджених блоках коду всередині відповідних розділів. Коли присутні кілька блоків YAML, усі блоки розбираються й зливаються в одне дерево токенів дизайну. Кожен ключ верхнього рівня схеми може бути визначений у всьому документі не більше одного разу; визначення того самого ключа верхнього рівня в кількох блоках є помилкою.

Приклад Front Matter:

```yaml
---
version: alpha
name: Daylight Prestige
colors:
  primary: "#1A1C1E"
  secondary: "#6C7278"
  tertiary: "#B8422E"
typography:
  h1:
    fontFamily: Public Sans
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -0.02em
---
```

Приклад розсіяних блоків YAML-коду:

````markdown
---
version: alpha
name: Daylight Prestige
description: Editorial design system with high-contrast neutrals.
---

## Colors

The palette is rooted in high-contrast neutrals and a single accent color.

```yaml
colors:
  primary: "#1A1C1E"
  secondary: "#6C7278"
  tertiary: "#B8422E"
```

## Typography

The typography strategy leverages Public Sans for headlines and narrative.

```yaml
typography:
  h1:
    fontFamily: Public Sans
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -0.02em
```
````

### Схема

Нижче наведено схему токенів дизайну:

```yaml
version: <string>          # optional, current version: "alpha"
name: <string>
description: <string>      # optional
omitted: <string[]|OmittedSection[]> # optional
colors:
  <token-name>: <Color>
  <group-name>:            # optional nested group
    <token-name>: <Color>
typography:
  <token-name>: <Typography>
  <group-name>:            # optional nested group
    <token-name>: <Typography>
rounded:
  <scale-level>: <Dimension>
  <group-name>:            # optional nested group
    <scale-level>: <Dimension>
spacing:
  <scale-level>: <Dimension | number>
  <group-name>:            # optional nested group
    <scale-level>: <Dimension | number>
motion:
  <token-name>: <Motion>
components:
  <component-name>:
    <token-name>: <string|token reference>
```

Заповнювач `<scale-level>` позначає іменований рівень у шкалі розмірів чи відступів. Поширені назви рівнів: `xs`, `sm`, `md`, `lg`, `xl` і `full`. Будь-який описовий рядок-ключ припустимий.

**Color**: значення кольору — будь-який припустимий рядок кольору CSS. Підтримувані формати:

- Hex: `#RGB`, `#RGBA`, `#RRGGBB`, `#RRGGBBAA`
- Іменовані кольори: `red`, `cornflowerblue`, `transparent`
- Функціональні: `rgb()`, `rgba()`, `hsl()`, `hsla()`, `hwb()`
- Широкогамутні: `oklch()`, `oklab()`, `lch()`, `lab()`
- Змішування: `color-mix(in srgb, ...)`

Усі значення кольорів внутрішньо перетворюються на sRGB для перевірки контрасту за WCAG. Початковий формат зберігається для показу й експорту.

Запис hex (`#RRGGBB`) лишається рекомендованим за замовчуванням завдяки простоті та широкій підтримці інструментами.

- `fontFamily` (string)
- `fontSize` (Dimension)
- `fontWeight` (number) — числове значення товщини шрифту (наприклад, `400`, `700`). У YAML його можна записати голим числом або рядком у лапках; обидва варіанти рівнозначні.
- `lineHeight` (Dimension | number) — приймає або Dimension (наприклад, `24px`, `1.5rem`), або число без одиниці (наприклад, `1.6`). Число без одиниці означає множник `fontSize` елемента, що є рекомендованою практикою CSS.
- `letterSpacing` (Dimension)
- `fontFeature` (string) — налаштовує
  [`font-feature-settings`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings).
- `fontVariation` (string) — налаштовує
  [`font-variation-settings`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variation-settings).

**Dimension**: значення розміру — це рядок із суфіксом одиниці. Припустимі одиниці: px, em, rem.

**Duration**: значення тривалості — це рядок із суфіксом одиниці `ms` (наприклад, `100ms`, `250ms`).

**Motion**: токен руху — це обʼєкт, що звʼязує назву руху за призначенням із його параметрами часу:

- `duration` (Duration) — тривалість переходу до завершення (наприклад, `100ms`, `250ms`).
- `delay` (Duration) — час очікування перед початком переходу (наприклад, `0ms`, `50ms`).
- `timingFunction` (string) — CSS-функція згладжування, як-от `linear`, `ease`, `ease-in`, `ease-out`, `ease-in-out`, `steps(...)` або `cubic-bezier(...)`.

**Omitted**: масив розділів, які навмисно пропущені в дизайн-системі. Він приглушує попередження лінтера про відсутні розділи (наприклад, colors, typography, spacing, rounded, motion, components). Кожен елемент може бути:

* Рядком із назвою розділу (наприклад, `spacing`)
* Обʼєктом вигляду `{ section: string, reason?: string }`, що звʼязує розділ із задокументованою причиною пропуску:
  ```yaml
  omitted:
    - spacing
    - section: rounded
      reason: "No rounded corners defined in brand book"
  ```

**Згруповані токени**: категорії токенів верхнього рівня (`colors`, `typography`, `rounded` і `spacing`) приймають необовʼязкові вкладені YAML-підмапи, щоб організувати токени в логічні групи. Групи є організаційними й не несуть поведінки. Назви на кшталт `light`, `dark`, `sm` і `lg` — це приклади, а не зарезервовані слова. Згруповані токени внутрішньо розгортаються в шляхи через крапку (наприклад, `<category>.<group-name>.<token-name>`) і можуть мати вкладеність до 20 рівнів. Змішування пласких ключів із дефісами (наприклад, `colors.primary-light`) і вкладених згрупованих ключів (наприклад, `colors.primary.light`), що дають однакові розгорнуті імена користувацьких властивостей CSS (`--color-primary-light`), лінтер відхиляє як помилку, так само як і дублікати шляхів токенів.

**Посилання на токени**: посилання на токен має бути в фігурних дужках і містити шлях через крапку до іншого значення в дереві YAML. Для більшості груп токенів посилання має вказувати на примітивне значення (наприклад, `colors.primary-60` чи `colors.light.surface`), а не на групу (наприклад, `colors` чи `colors.light`). У розділі `components` дозволені посилання на складені значення (наприклад, `{typography.label-md}` чи `{typography.sm.headline-lg}`).

## Зовнішні посилання

Зовнішнє посилання в прозі `DESIGN.md` — це вбудований фрагмент коду, увесь вміст якого відповідає `@<path>[#<fragment>]`. `<path>` використовує розділювачі `/`, не містить пробілів і закінчується розширенням файлу. Будь-що інше — звичайний код або проза.

| Текст | Посилання? |
|---|---|
| `@components/button.html` | Так |
| `@tokens.json` | Так |
| `@media`, `@font-face` | Ні: немає розширення файлу |
| `@scope/package` | Ні: немає розширення файлу |
| @components/button.html без фрагмента коду | Ні: уникає кінцевої пунктуації та згадок користувачів |

`#<fragment>` називає одну частину цільового файлу. Фрагмент — це непрозора назва без пробілів, зміст якої залежить від типу цільового файлу:

* **Markdown (`.md`, `.markdown`):** заголовок, що зіставляється за своїм slug (наприклад, `@guides/color.md#contrast`).
* **HTML (`.html`, `.htm`):** `id` елемента або маркер `<!-- COMPONENT: name -->` (наприклад, `@components/button.html#button-primary`).
* **Запасний варіант:** споживач, що не розуміє фрагмента для даного типу файлу, ігнорує фрагмент, використовує весь файл і не має вважати посилання зламаним.

Шляхи ключів у файлах даних, експортовані назви у вихідному коді й іменовані правила в таблицях стилів зарезервовані для майбутніх версій із тим самим синтаксисом.

Кожне посилання, і в `DESIGN.md`, і в будь-якому файлі, на який він посилається, розв'язується від каталогу, де лежить `DESIGN.md`, а ніколи не від файлу, в якому посилання зустрілось:

```text
DESIGN.md
guides/color.md          contains `@components/card.html`
components/card.html     <- resolves here, not guides/components/card.html
```

Той самий рядок усюди називає той самий файл, що тримає граф посилань стабільним, з якого б файлу агент не читав. Початковий `/` або будь-який шлях, що виходить за межі каталогу `DESIGN.md`, є помилкою.

Правило `broken-ref` перевіряє зовнішні `@`-посилання нарівні з посиланнями на токени:

* Початковий `/` або шлях, що виходить за межі каталогу `DESIGN.md`, є `error`.
* Відсутній цільовий файл або відсутній якір фрагмента Markdown чи HTML є `warning`.
* Фрагмент у файлі будь-якого іншого типу фіксується (`info`) без попередження.

## Розділи

Кожен `DESIGN.md` має однакову структуру. Розділи можна пропускати, якщо вони не стосуються вашого проєкту, але наявні мають іти в наведеній нижче послідовності. Усі розділи використовують заголовки `<h2>` (`##`). Необовʼязковий заголовок `<h1>` може зʼявитися для назви документа, але не розбирається як розділ.

#### Порядок розділів

1. **Огляд** (`Overview`; також: `Brand & Style`)
2. **Кольори** (`Colors`)
3. **Типографіка** (`Typography`)
4. **Макет** (`Layout`; також: `Layout & Spacing`)
5. **Підвищення й глибина** (`Elevation & Depth`; також: `Elevation`)
6. **Форми** (`Shapes`)
7. **Рух і мікровзаємодія** (`Motion & Micro-interaction`; також: `Motion & Micro-interactions`, `Motion`)
8. **Голос і контент-стратегія** (`Voice & Content Strategy`)
9. **Компоненти** (`Components`)
10. **Що робити і чого не робити** (`Do's and Don'ts`)

Назви розділів у самому файлі `DESIGN.md` пиши так, як у дужках (англійською): їх розпізнає лінтер.

#### Проза й токени

### Огляд

Також відомий як «Brand & Style».

Цей розділ — цілісний опис вигляду й відчуття продукту. Він визначає особистість бренду, сегмент і емоційну реакцію, яку має викликати інтерфейс, наприклад, чи має він відчуватися грайливим чи професійним, щільним чи просторим. Він слугує базовим контекстом для високорівневих стилістичних рішень агента, коли конкретне правило чи токен явно не визначені.

### Кольори

Цей розділ визначає палітри кольорів дизайн-системи.

Принаймні палітра `primary` має бути визначена (на верхньому рівні або всередині групи), а додаткові палітри можна визначати за потреби.

Коли є кілька палітр кольорів, дизайн-система може призначити смислову роль кожній палітрі. Поширена конвенція — називати палітри в такому порядку: `primary`, `secondary`, `tertiary` і `neutral`.

Приклад:

```markdown
## Colors

The palette is rooted in high-contrast neutrals and a single, evocative accent color.

- **Primary (#1A1C1E):** A deep ink used for headlines and core text to provide
  maximum readability and a sense of permanence.
- **Secondary (#6C7278):** A sophisticated slate used primarily for utilitarian
  elements like borders, captions, and metadata.
- **Tertiary (#B8422E):** A vibrant earthy red as the sole driver for
  interaction, used exclusively for primary actions and critical highlights.
- **Neutral (#F7F5F2):** A warm limestone that serves as the foundation for all
  pages, providing a softer, more organic feel than pure white.
```

#### Токени дизайну

Розділ `colors` визначає всі токени кольору. Токени кольору слід виводити з ключових палітр кольорів, визначених у прозі markdown. Точне зіставлення палітр кольорів із токенами кольору може йти за будь-якою послідовною конвенцією іменування.

Це
map\<string, Color> (з необовʼязковими вкладеними підмапами груп), що звʼязує назву або шлях через крапку до групи токена кольору з його значенням.

```yaml
colors:
  primary: "#1A1C1E"
  secondary: "#6C7278"
  tertiary: "#B8422E"
  neutral: "#F7F5F2"
```

Для адаптивних світлої й темної тем незалежні від режиму брендові та смислові ролі можуть лишатися на верхньому рівні, а залежні від режиму токени поверхні й тексту групуються в необовʼязкових підмапах `light` і `dark`:

```yaml
colors:
  primary: "#647D66"
  on-primary: "#FFFFFF"
  secondary: "#FF8A65"
  on-secondary: "#FFFFFF"
  error: "#BA1A1A"
  light:
    surface: "#FAFDF7"
    on-surface: "#1A1C19"
    surface-container: "#FFFFFF"
    surface-container-low: "#F4F7F1"
  dark:
    surface: "#10130E"
    on-surface: "#E2E4DE"
    surface-container: "#1A1C19"
    surface-container-low: "#14170F"
```

### Типографіка

Цей розділ визначає рівні типографіки.

Більшість дизайн-систем мають 9–15 рівнів типографіки. Дизайн-система може приписати роль кожному рівню типографіки.

Поширена конвенція іменування рівнів типографіки — смислові категорії, як-от `headline`, `display`, `body`, `label`, `caption`. Кожну категорію можна поділити на розміри, як-от `small`, `medium` і `large`.

Приклад:

```markdown
## Typography

The typography strategy leverages two distinct weights of **Public Sans** for
the narrative and **Space Grotesk** for technical data.

- **Headlines:** Set in Public Sans Semi-Bold to establish an institutional
  and trustworthy voice.
- **Body:** Public Sans Regular at 16px ensures contemporary professionalism
  and long-form readability.
- **Labels:** Space Grotesk is used for all technical data, timestamps, and
  metadata. Its geometric construction evokes the precision of a digital
  stopwatch. Labels are strictly uppercase with generous letter spacing.
```

#### Токени дизайну

Розділ `typography` визначає точні властивості шрифту для токенів дизайну типографіки.

Це
map\<string, Typography> (з необовʼязковими вкладеними підмапами груп).

```yaml
typography:
  h1:
    fontFamily: Public Sans
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -0.02em
  body-md:
    fontFamily: Public Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  label-caps:
    fontFamily: Space Grotesk
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0.1em
```

Для адаптивної типографіки токени можна групувати в підмапах брейкпоінтів, а стилі, незалежні від брейкпоінта, лишати на верхньому рівні. Рекомендовані (але не обовʼязкові) назви груп для адаптивного дизайну — `sm`, `md`, `lg` і `xl` (мобільний, планшет, ноутбук і настільний відповідно):

```yaml
typography:
  body-md:
    fontFamily: Public Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  sm:
    headline-lg:
      fontFamily: Public Sans
      fontSize: 32px
      fontWeight: 600
      lineHeight: 1.15
  lg:
    headline-lg:
      fontFamily: Public Sans
      fontSize: 48px
      fontWeight: 600
      lineHeight: 1.1
```

### Макет

Також відомий як «Layout & Spacing».

Цей розділ описує стратегію макета й відступів.

Багато дизайн-систем дотримуються макета на сітці. Інші, як-от Liquid Glass, використовують поля, безпечні зони й динамічні відступи.

Приклад:

```markdown
## Layout

The layout follows a **Fluid Grid** model for mobile devices and a
**Fixed-Max-Width Grid** for desktop (max 1200px).

A strict 8px spacing scale (with a 4px half-step for micro-adjustments) is used to maintain a consistent rhythm. Components are grouped using "containment" principles, where related items are housed in cards with generous internal padding (24px) to emphasize the soft, approachable nature of the brand.
```

#### Токени дизайну

Розділ spacing визначає токени дизайну відступів. Вони можуть включати одиниці відступів, корисні для реалізації моделі макета. Наприклад, макет на фіксованій сітці може мати одиниці відступів для охоплення колонок, проміжків і полів.

Це
map\<string, Dimension | number> (з необовʼязковими вкладеними підмапами груп), що звʼязує ідентифікатор шкали відступів або шлях групи зі значенням розміру чи числом без одиниці (наприклад, кількість колонок чи співвідношення).

```yaml
spacing:
  base: 16px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 32px
  xl: 64px
  gutter: 24px
  margin: 32px
```

Для адаптивних метрик макета токени відступів також можна групувати в підмапах брейкпоінтів (рекомендовано: `sm`, `md`, `lg` і `xl` для мобільного, планшета, ноутбука й настільного відповідно):

```yaml
spacing:
  base: 16px
  xs: 4px
  sm:
    gutter: 16px
    margin: 16px
    columns: 4
  lg:
    gutter: 24px
    margin: 32px
    columns: 12
```

### Підвищення й глибина

Також відоме як «Elevation».

Цей розділ описує, як візуальна ієрархія передається залежно від стилю дизайну. Якщо підвищення використовується, він визначає потрібне оформлення (поширення, розмиття, колір). Для пласких дизайнів цей розділ пояснює альтернативні способи передати візуальну ієрархію (наприклад, рамки, контраст кольорів).

Приклад:

```markdown
## Elevation & Depth

Depth is achieved through **Tonal Layers** rather than heavy shadows. The
background uses a soft off-white or very light green, while primary content sits on pure white cards.
```

### Форми

Цей розділ описує, як оформлені візуальні елементи.

Приклад:

```markdown
## Shapes

The shape language is defined by **Architectural Sharpness**. All interactive
elements, containers, and inputs utilize a minimal **4px corner radius**. This
provides just enough softness to feel modern while maintaining a rigid,
engineered aesthetic.
```

#### Токени дизайну

Розділ `rounded` визначає токени дизайну для заокруглених кутів, що використовуються в
кнопках, картках та інших прямокутних формах.

Це map\<string, Dimension> (з необовʼязковими вкладеними підмапами груп).

```yaml
rounded:
  sm: 4px
  md: 8px
  lg: 12px
  full: 9999px
```

### Рух і мікровзаємодія

Також відомий як «Motion & Micro-interactions» або «Motion».

Цей розділ описує, як рухається інтерфейс. Він поєднує правила хореографії в прозі зі структурованими токенами `motion`, щоб переходи були послідовними й зважали на налаштування руху користувача:

* **Що рухається**: зміни стану інтерактивних елементів, поверхні, що зʼявляються й зникають, і завантаження вмісту, а також те, що навмисно не рухається.
* **Ритм тривалості**: малі локальні зміни швидші за великі структурні переходи.
* **Намір згладжування**: елементи, що входять на екран, сповільнюються, елементи, що виходять, прискорюються, а елементи, що лишаються на екрані, використовують симетричну криву.
* **Стриманість**: дотримуйся `prefers-reduced-motion` і не анімуй властивості, що змушують перераховувати макет (віддавай перевагу `transform` і `opacity`).

Приклад:

```markdown
## Motion & Micro-interaction

Motion is quick and understated. Interactive feedback lands within a tenth of a second so the interface feels immediate, while surfaces that enter the screen take longer and decelerate. Nothing loops, and nothing moves purely for decoration. Honor `prefers-reduced-motion`.
```

#### Токени дизайну

Розділ `motion` визначає токени руху з назвами за призначенням (як-от `state-change`, `surface-enter` і `surface-exit`), а не сирі позначки швидкості. Кожен запис звʼязує смислову назву руху з його параметрами часу (`duration`, `delay` і `timingFunction`).

Це map\<string, Motion>.

```yaml
motion:
  state-change:
    duration: 100ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 250ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

### Голос і контент-стратегія

Голос і контент-стратегія: правила лежать у розділі картки «Тон голосу» та в https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/brend/references/tone-of-voice.md. У файлі дизайну тримай лише вказівник на них.

### Компоненти

Цей розділ дає настанови зі стилю для атомів-компонентів у дизайн-системі. Нижче наведено поширені типи компонентів. Дизайн-системам радять визначати додаткові компоненти, доречні для їхньої предметної галузі.

* **Кнопки**: охоплює основні, другорядні й третинні варіанти, зокрема розміри, відступи та стани.
* **Чіпи**: охоплює чіпи вибору, фільтра й дії.
* **Списки**: охоплює стиль елементів списку, роздільників, а також початкових і кінцевих елементів.
* **Підказки**: охоплює позиціювання, кольори й час.
* **Чекбокси**: охоплює стани позначено, не позначено й невизначено.
* **Радіокнопки**: охоплює стани обрано й не обрано.
* **Поля введення**: охоплює текстові поля, текстові області, підписи, допоміжний текст і стани помилки.

> **Примітка:** специфікація компонентів активно розвивається. Поточна структура дає свідому гнучкість для визначень компонентів, специфічних для галузі, поки специфікація дозріває.

#### Токени дизайну

Розділ components визначає набір токенів дизайну, що забезпечують послідовний стиль поширених компонентів. Це map\<string, map\<string, string>>, що звʼязує ідентифікатор компонента з групою назв підтокенів і значень. Значення токенів дизайну можуть бути літеральними або посиланнями на раніше визначені токени дизайну.

**Варіанти**. Компонент може мати варіант для різних станів UI, як-от активний, наведення, натиснутий тощо. Ці варіанти компонента можна визначати під іншим, але повʼязаним ключем, наприклад, «button-primary», «button-primary-hover», «button-primary-active». Агент розгляне всі варіанти й ухвалить відповідні рішення зі стилізації.

```yaml
components:
  button-primary:
    backgroundColor: "{colors.primary-60}"
    textColor: "{colors.primary-20}"
    rounded: "{rounded.md}"
    padding: 12px
  button-primary-hover:
    backgroundColor: "{colors.primary-70}"
```

#### Токени властивостей компонента

Кожен компонент має набір властивостей, які самі є токенами дизайну:

- backgroundColor: \<Color\>
- textColor: \<Color\>
- typography: \<Typography\>
- rounded: \<Dimension\>
- padding: \<Dimension\>
- size: \<Dimension\>
- height: \<Dimension\>
- width: \<Dimension\>

Розділ components може використовувати [зовнішні посилання](#зовнішні-посилання), щоб вказувати на подальше розроблення набору компонентів, як-от шаблони компонентів в HTML або вихідний код компонентів у JSX.

```markdown
## Components

Component implementations live as individual HTML sticker sheet files in `components/`. Each file contains the canonical, styled HTML components with `<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Buttons** → `@components/button.html` — `button-primary`, `button-secondary`, `button-tertiary`, `button-icon`
- **Cards** → `@components/card.html` — `card-elevated`, `card-outlined`
- **Input Fields** → `@components/input-field.html` — `input-default`, `input-error`, `input-disabled`
```

### Що робити і чого не робити

Цей розділ дає практичні настанови й поширені пастки. Вони слугують запобіжниками під час створення дизайнів.

```markdown
## Do's and Don'ts

- Do use the primary color only for the single most important action per screen
- Don't mix rounded and sharp corners in the same view
- Do maintain WCAG AA contrast ratios (4.5:1 for normal text)
- Don't use more than two font weights on a single screen
```

## Рекомендовані назви токенів (ненормативні)

Наведені нижче назви часто використовують у дизайн-системах. Вони не обовʼязкові, а подані як орієнтир для послідовності.

**Кольори:** `primary`, `secondary`, `tertiary`, `neutral`, `surface`, `on-surface`, `error`

**Типографіка:** `headline-display`, `headline-lg`, `headline-md`, `body-lg`, `body-md`, `body-sm`, `label-lg`, `label-md`, `label-sm`

**Заокруглення:** `none`, `sm`, `md`, `lg`, `xl`, `full`

**Рух:** `state-change`, `surface-enter`, `surface-exit`

**Групи режимів теми:** `light`, `dark`

**Групи адаптивних брейкпоінтів:** `sm` (мобільний), `md` (планшет), `lg` (ноутбук), `xl` (настільний)

Джерело: gl/design-spec — https://github.com/google-labs-code/design.md/blob/HEAD/docs/spec.md
