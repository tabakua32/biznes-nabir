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

### Модифікатори стилю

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

## Носії, потрібні брендбуку [БЕЗ ДОНОРА]

З ТЗ спринту, складова 7.

- Онлайн: допис, сторіс, аватар.
- Офлайн: вивіска, пакування, візитка чи мерч.
- У брендбуку показано щонайменше 4 носії.
- Модифікатори вище покривають візитку, фірмовий бланк, вивіску в офісі, транспорт і одяг. Модифікатори промптів для допису, сторіс, аватара й пакування: [ПОТРІБНЕ РІШЕННЯ: донора немає; писати їх із базової структури промпта вище чи лишити інструменту зображень власника? Поки що: будуй їх із базової структури промпта вище й кажи, що донора для них немає.]

Джерело: uu/cip-prompts — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/design/references/cip-prompt-engineering.md
