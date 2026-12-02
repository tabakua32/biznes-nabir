# Носії бренду

Читай на кроці 7 SKILL.md.

## Інженерія промптів для CIP-макетів

### Базова структура промпта

```
Professional corporate identity mockup photograph showing [DELIVERABLE] for brand '[BRAND_NAME]', [STYLE] design style, using colors [COLORS], [TYPOGRAPHY] typography, logo placement: [PLACEMENT], [MATERIALS] materials with [FINISHES] finish, [CONTEXT] setting, [MOOD] mood, photorealistic product photography, soft natural lighting, high quality professional shot, 8k resolution detailed
```

### Модифікатори під конкретний виріб

#### Візитка
```
business card on marble surface, stack of cards, premium paper texture, soft shadows, 45 degree angle
```

#### Фірмовий бланк
```
letterhead flat lay with envelope and pen, velvet fabric background, brand stationery set, overhead view
```

#### Вивіска в офісі
```
3D logo signage on office wall, modern lobby interior, backlit LED, brushed metal finish, architectural photography
```

#### Брендований транспорт
```
branded vehicle on urban street, 3/4 front angle view, professional car wrap, motion blur background optional
```

#### Одяг (поло, футболка)
```
folded polo shirt on clean background, embroidered logo on chest, premium fabric texture, product photography
```

#### Допис (стрічка Instagram / Facebook)
```
social media feed post design for brand '[BRAND_NAME]', 4:5 vertical format 1080x1350, [COLORS] palette, bold simple composition, one focal subject, generous empty area in the [TOP/BOTTOM] third reserved for headline text, logo small in corner, no text rendered in image
```

#### Сторіс
```
vertical story design 9:16 format 1080x1920 for brand '[BRAND_NAME]', [COLORS] palette, full-bleed background, central subject in the middle 60% of the frame, top 250px and bottom 250px kept clear of important elements, space for a call-to-action sticker, no text rendered in image
```

#### Аватар
```
square 1:1 profile avatar for brand '[BRAND_NAME]', logo mark centered on solid [BACKGROUND_COLOR] background, fits inside a circular crop with safe margin, high contrast, readable at 110x110 px, flat clean design, no small details, no text other than the logo
```

#### Пакування
```
product packaging mockup for brand '[BRAND_NAME]', [PACKAGE_TYPE: box / paper bag / label on jar / pouch], logo on front panel, [COLORS] colors, [MATERIALS] material with [FINISHES] finish, 3/4 angle on neutral surface, soft studio lighting, photorealistic product photography
```

Правила для чотирьох носіїв вище:
- Текст допису й сторіс накладає власник у редакторі (Canva чи подібному) поверх зображення: генератор зображень часто спотворює літери, тому в промпті лишаємо вільну зону й пишемо `no text rendered in image`.
- Кольори, шрифт і логотип — лише з `kartky/DESIGN.md`; у `[COLORS]` підставляй HEX-коди звідти.
- До кожного промпту додавай модифікатори якості й негативний промпт нижче.

### Модифікатори стилю зображень

#### Корпоративний мінімалізм
```
clean minimal aesthetic, white space, subtle shadows, matte finish, professional
```

#### Люксовий преміум
```
dark background, dramatic rim lighting, gold accents, premium materials, sophisticated
```

#### Сучасні технології
```
gradient colors, geometric elements, clean surfaces, futuristic, innovative
```

#### Теплий органічний
```
natural materials, kraft paper texture, warm lighting, authentic, artisan
```

### Модифікатори освітлення

- **Студійне:** `professional studio lighting, even illumination`
- **Природне:** `soft natural daylight, window light`
- **Драматичне:** `dramatic rim light, dark background, high contrast`
- **Тепле:** `warm golden hour lighting, cozy atmosphere`

### Модифікатори контексту

- **Мармуровий стіл:** `white marble surface, soft shadows, luxury`
- **Дерев'яний стіл:** `warm wood grain, natural, artisan`
- **Офісний інтер'єр:** `modern office environment, architectural`
- **Вид зверху:** `overhead view, organized arrangement`
- **Життєва ситуація:** `in-use context, human element`

### Модифікатори якості

Завжди додавай:
```
photorealistic, professional photography, high quality, 8k resolution, detailed, sharp focus
```

### Негативні промпти (чого уникати)

```
blurry, low quality, distorted text, misspelled, amateur, clipart, cartoon, illustration, watermark
```

## Носії, потрібні брендбуку

З ТЗ спринту, складова 7.

- Онлайн: допис, сторіс, аватар.
- Офлайн: вивіска, пакування, візитка чи мерч.
- У брендбуку показано щонайменше 4 носії.
- Модифікатори вище покривають усі носії брендбуку: допис, сторіс, аватар, пакування, візитку, фірмовий бланк, вивіску в офісі, транспорт і одяг.
