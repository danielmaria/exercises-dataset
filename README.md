<div align="center">

# 💪 Exercises Dataset

<p>
  <img src="videos/0025-EIeI8Vf.gif" width="120" alt="barbell bench press" />
  <img src="videos/0043-qXTaZnJ.gif" width="120" alt="barbell full squat" />
  <img src="videos/0032-ila4NZS.gif" width="120" alt="barbell deadlift" />
  <img src="videos/0652-lBDjFxJ.gif" width="120" alt="pull-up" />
  <img src="videos/0294-NbVPDMW.gif" width="120" alt="dumbbell biceps curl" />
  <img src="videos/0334-DsgkuIt.gif" width="120" alt="dumbbell lateral raise" />
</p>

**1,324 fitness exercises with metadata, multilingual instructions, and media assets.**

[![Exercises](https://img.shields.io/badge/Exercises-1324-blue?style=flat-square)](data/exercises.json)
[![Format](https://img.shields.io/badge/Format-JSON-orange?style=flat-square)](#-file-structure)
[![Languages](https://img.shields.io/badge/Languages-10-green?style=flat-square)](#-data-schema)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20media-blue?style=flat-square)](LICENSE)

</div>

---

## 📦 Overview

This repository contains a centralized exercise database used in JavaScript projects. All data is stored in `data/exercises.json` as a JSON array of 1,324 exercise records, each with:

- **Metadata**: ID, name, category, body part, equipment, target muscle, secondary muscles
- **Multilingual instructions**: English, Spanish, Italian, Turkish, Russian, Chinese, Hindi, Polish, Korean, French
- **Media**: 180×180 thumbnail image and animation GIF for each exercise
- **Attribution**: Media source and creation timestamp

---

## 🚀 Quick Start

Load exercises in your JavaScript project:

```javascript
const exercises = require('./data/exercises.json');

// Find by ID
const ex = exercises.find(e => e.id === '0001');
console.log(ex.name); // "3/4 sit-up"

// Filter by category
const chest = exercises.filter(e => e.category === 'chest');

// Filter by equipment
const bodyweight = exercises.filter(e => e.equipment === 'body weight');

// Get all unique categories
const categories = [...new Set(exercises.map(e => e.category))];

// Access instructions in specific languages
console.log(ex.instruction_steps.en);  // English steps (array)
console.log(ex.instruction_steps.es);  // Spanish steps

// Get media paths
console.log(ex.image);   // "images/0001-2gPfomN.jpg"
console.log(ex.gif_url); // "videos/0001-2gPfomN.gif"
```

---

## 📂 File Structure

```
data/
├── exercises.json           # 1,324 exercise records (main data file)
└── exercises.schema.json    # JSON Schema for validation

images/                      # 180×180 thumbnails (1,324 total)
videos/                      # 180×180 animation GIFs (1,324 total)
```

---

## 🗂️ Data Schema

Each exercise record contains:

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique 4-digit identifier (e.g., `"0001"`) |
| `name` | string | Exercise name |
| `category` | string | Body part (e.g., `"chest"`, `"back"`) |
| `body_part` | string | Same as category |
| `equipment` | string | Equipment needed (e.g., `"dumbbell"`, `"body weight"`) |
| `target` | string | Primary muscle (e.g., `"biceps"`) |
| `muscle_group` | string | Synergist muscle group |
| `secondary_muscles` | array | Additional muscles engaged |
| `instruction_steps` | object | Steps by language (`en`, `es`, `it`, `tr`, `ru`, `zh`, `hi`, `pl`, `ko`, `fr`) |
| `image` | string | Path to 180×180 thumbnail |
| `gif_url` | string | Path to 180×180 animation GIF |
| `media_id` | string | Original media reference |
| `attribution` | string | © Gym visual — https://gymvisual.com/ |
| `created_at` | string | ISO 8601 timestamp |

### Example Record

```json
{
  "id": "0001",
  "name": "3/4 sit-up",
  "category": "waist",
  "body_part": "waist",
  "equipment": "body weight",
  "instruction_steps": {
    "en": [
      "Lie flat on your back with your knees bent and feet flat on the ground.",
      "Place your hands behind your head with your elbows pointing outwards.",
      "Engaging your abs, slowly lift your upper body off the ground, curling forward until your torso is at a 45-degree angle.",
      "Pause for a moment at the top, then slowly lower your upper body back down to the starting position.",
      "Repeat for the desired number of repetitions."
    ],
    "es": [...],
    "pt": [...]
  },
  "muscle_group": "hip flexors",
  "secondary_muscles": ["hip flexors", "lower back"],
  "target": "abs",
  "image": "images/0001-2gPfomN.jpg",
  "gif_url": "videos/0001-2gPfomN.gif",
  "media_id": "2gPfomN",
  "created_at": "2026-03-18T12:31:32.854798+00:00",
  "attribution": "© Gym visual — https://gymvisual.com/"
}
```

---

## 📊 Available Data

**Exercises by Body Part** (1,324 total):
- Upper Arms: 292
- Upper Legs: 227
- Back: 203
- Waist: 169
- Chest: 163
- Shoulders: 143
- Lower Legs: 59
- Lower Arms: 37
- Cardio: 29
- Neck: 2

**Exercises by Equipment**:
- Body Weight: 325
- Dumbbell: 294
- Cable: 157
- Barbell: 154
- Leverage Machine: 81
- Band: 54
- Smith Machine: 48
- Kettlebell: 41
- And more...

---

## 📋 Summary for LLM Prompts

Use this when generating features or integrations that interact with the exercises database:

> This project uses a centralized exercise database stored in `data/exercises.json`. The file contains 1,324 exercise records, each with id, name, category, body_part, equipment, target, muscle_group, secondary_muscles, instruction_steps (multilingual array of strings in 10 languages), image path, gif_url, media_id, and created_at timestamp.
>
> Key details:
> - Load exercises with: `const exercises = require('./data/exercises.json')`
> - Filter by category, equipment, target muscle, etc.
> - Access instructions via `exercise.instruction_steps.en` (or other language codes)
> - Media paths: `exercise.image` (thumbnail) and `exercise.gif_url` (animation)
> - All 1,324 exercises have both image and GIF assets in `images/` and `videos/` folders
> - The JSON Schema is available at `data/exercises.schema.json` for validation

---

## 📄 License

- **Code & data**: MIT License
- **Media** (images & GIFs): © [Gym visual](https://gymvisual.com/) — redistributed with permission
- See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for details
