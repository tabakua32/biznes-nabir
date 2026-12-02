# Brand carriers

Read at step 7 of SKILL.md.

## CIP Mockup Prompt Engineering

### Base Prompt Structure

```
Professional corporate identity mockup photograph showing [DELIVERABLE] for brand '[BRAND_NAME]', [STYLE] design style, using colors [COLORS], [TYPOGRAPHY] typography, logo placement: [PLACEMENT], [MATERIALS] materials with [FINISHES] finish, [CONTEXT] setting, [MOOD] mood, photorealistic product photography, soft natural lighting, high quality professional shot, 8k resolution detailed
```

### Deliverable-Specific Modifiers

#### Business Card
```
business card on marble surface, stack of cards, premium paper texture, soft shadows, 45 degree angle
```

#### Letterhead
```
letterhead flat lay with envelope and pen, velvet fabric background, brand stationery set, overhead view
```

#### Office Signage
```
3D logo signage on office wall, modern lobby interior, backlit LED, brushed metal finish, architectural photography
```

#### Vehicle Branding
```
branded vehicle on urban street, 3/4 front angle view, professional car wrap, motion blur background optional
```

#### Apparel (Polo/T-Shirt)
```
folded polo shirt on clean background, embroidered logo on chest, premium fabric texture, product photography
```

### Style Modifiers

#### Corporate Minimal
```
clean minimal aesthetic, white space, subtle shadows, matte finish, professional
```

#### Luxury Premium
```
dark background, dramatic rim lighting, gold accents, premium materials, sophisticated
```

#### Modern Tech
```
gradient colors, geometric elements, clean surfaces, futuristic, innovative
```

#### Warm Organic
```
natural materials, kraft paper texture, warm lighting, authentic, artisan
```

### Lighting Modifiers

- **Studio:** `professional studio lighting, even illumination`
- **Natural:** `soft natural daylight, window light`
- **Dramatic:** `dramatic rim light, dark background, high contrast`
- **Warm:** `warm golden hour lighting, cozy atmosphere`

### Context Modifiers

- **Marble desk:** `white marble surface, soft shadows, luxury`
- **Wooden table:** `warm wood grain, natural, artisan`
- **Office interior:** `modern office environment, architectural`
- **Flat lay:** `overhead view, organized arrangement`
- **Lifestyle:** `in-use context, human element`

### Quality Modifiers

Always include:
```
photorealistic, professional photography, high quality, 8k resolution, detailed, sharp focus
```

### Negative Prompts (what to avoid)

```
blurry, low quality, distorted text, misspelled, amateur, clipart, cartoon, illustration, watermark
```

## Carriers the brand guide needs [NO DONOR]

From the sprint spec, component 7.

- Online: a post, a story, an avatar.
- Offline: a sign, packaging, a business card or merch.
- The brand guide shows at least 4 carriers.
- The modifiers above cover a business card, a letterhead, office signage, a vehicle and apparel. Prompt modifiers for a post, a story, an avatar and packaging: [NEEDS DECISION: no donor; write them from the base prompt structure above, or leave them to the owner's image tool? Meanwhile: build them from the base prompt structure above and say they have no donor.]

Source: uu/cip-prompts — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/design/references/cip-prompt-engineering.md
