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

**A remote exercise database accessed via HTTP requests. 1,325 exercises with metadata, names and instructions in English and Portuguese, suggested alternatives, and media assets.**

[![Exercises](https://img.shields.io/badge/Exercises-1325-blue?style=flat-square)](data/exercises.json)
[![Access](https://img.shields.io/badge/Access-HTTP-brightgreen?style=flat-square)](#-fetching-data-via-http)
[![Format](https://img.shields.io/badge/Format-JSON-orange?style=flat-square)](#-data-schema)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20media-blue?style=flat-square)](LICENSE)

</div>

---

## 📦 What This Is

A remote data source for other projects to consume via HTTP requests. Your application fetches exercise data, metadata, and media from this repository without needing local files.

This is a fork of [hasaneyldrm/exercises-dataset](https://github.com/hasaneyldrm/exercises-dataset). Its data has diverged: names and instructions are in English and Brazilian Portuguese only, and some exercises list suggested alternatives.

---

## 🚀 Fetching Data via HTTP

### 1. Get All Exercises (JSON)

Fetch the complete dataset:

```javascript
const response = await fetch(
  'https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/data/exercises.json'
);
const exercises = await response.json();

console.log(exercises.length); // 1325
```

### 2. Find an Exercise

```javascript
const response = await fetch(
  'https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/data/exercises.json'
);
const exercises = await response.json();

// Find by ID
const exercise = exercises.find(e => e.id === '0001');
console.log(exercise.name.en); // "3/4 sit-up"
console.log(exercise.name.pt); // "Abdominal 3/4"
```

### 3. Filter Exercises

```javascript
const response = await fetch(
  'https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/data/exercises.json'
);
const exercises = await response.json();

// Get all chest exercises
const chest = exercises.filter(e => e.category === 'chest');

// Get all bodyweight exercises
const bodyweight = exercises.filter(e => e.equipment === 'body weight');
```

### 4. Fetch Exercise Media (Image)

Once you have an exercise record, fetch its image:

```javascript
const exercise = exercises.find(e => e.id === '0001');

// Build the raw GitHub URL for the image
const imageUrl = `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/${exercise.image}`;

// Now fetch the image
const imageResponse = await fetch(imageUrl);
const imageBlob = await imageResponse.blob();
const objectUrl = URL.createObjectURL(imageBlob);

// Use in HTML
document.querySelector('img').src = objectUrl;
```

### 5. Fetch Exercise Media (GIF)

```javascript
const exercise = exercises.find(e => e.id === '0001');

// Build the raw GitHub URL for the GIF
const gifUrl = `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/${exercise.gif_url}`;

// Use directly in HTML
document.querySelector('img').src = gifUrl;
```

### 6. Get Suggested Alternatives

```javascript
const exercise = exercises.find(e => e.id === '0201');

// The field is optional, so fall back to an empty list
const alternatives = (exercise.alternatives ?? [])
  .map(id => exercises.find(e => e.id === id));
```

### Complete Example

```javascript
async function getExerciseWithMedia(exerciseId) {
  // 1. Fetch all exercises
  const response = await fetch(
    'https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/data/exercises.json'
  );
  const exercises = await response.json();
  
  // 2. Find the exercise
  const exercise = exercises.find(e => e.id === exerciseId);
  if (!exercise) return null;
  
  // 3. Build media URLs
  const imageUrl = `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/${exercise.image}`;
  const gifUrl = `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/${exercise.gif_url}`;
  
  return {
    id: exercise.id,
    name: exercise.name,
    category: exercise.category,
    equipment: exercise.equipment,
    target: exercise.target,
    instructions: exercise.instruction_steps.en, // or .pt
    image: imageUrl,
    gif: gifUrl
  };
}

// Usage
const ex = await getExerciseWithMedia('0001');
console.log(ex.name.en);     // "3/4 sit-up"
console.log(ex.image);       // Full URL to image
console.log(ex.gif);         // Full URL to GIF
console.log(ex.instructions); // Array of instruction steps
```

---

## 📂 File Structure

The repository contains:

```
data/
├── exercises.json           # All 1,325 exercise records
├── exercises.schema.json    # JSON Schema for reference
└── muscles.json             # English and Portuguese names of muscles and body parts

images/                      # 180×180 thumbnails
videos/                      # 180×180 animation GIFs
```

### Raw GitHub URLs

- **JSON Data**: `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/data/exercises.json`
- **Images**: `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/images/{filename}`
- **GIFs**: `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/videos/{filename}`

---

## 🗂️ Data Schema

Each exercise record contains:

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique 4-digit identifier (e.g., `"0001"`) |
| `name` | object | Exercise name by language (`en`, `pt`) |
| `category` | string | Body part (e.g., `"chest"`, `"back"`) |
| `body_part` | string | Same as category |
| `equipment` | string | Equipment needed (e.g., `"dumbbell"`, `"body weight"`) |
| `target` | string | Primary muscle (e.g., `"biceps"`) |
| `muscle_group` | string | Synergist muscle group |
| `secondary_muscles` | array | Additional muscles engaged |
| `instruction_steps` | object | Steps by language (`en`, `pt`), each an array of strings |
| `alternatives` | array, optional | Ids of 1 to 5 suggested alternative exercises, best option first (e.g., `["0200", "0241"]`) |
| `image` | string | Path to 180×180 thumbnail (e.g., `"images/0001-2gPfomN.jpg"`) |
| `gif_url` | string | Path to 180×180 GIF (e.g., `"videos/0001-2gPfomN.gif"`) |
| `media_id` | string | Original media reference |
| `attribution` | string | Media credit: © Gym visual — https://gymvisual.com/, except `5202` (original illustration) |
| `created_at` | string | ISO 8601 timestamp |

### Alternatives

- `alternatives` is only present when an exercise has suggestions.
- They are **suggestions, not automatic swaps**: a coach should decide which ones are safe for each person.
- They go **one direction only**: if A lists B, B does not necessarily list A, because B may be harder or riskier.
- Every id exists in the dataset, and an exercise never lists itself. Existing ids are never changed or reused.

Check them after editing the data (Python standard library only):

```bash
python3 scripts/check-alternatives.py
```

It fails on unknown ids and self-references. It only warns when `target` or `body_part` differ, because some differences are valid.

### Example Record

```json
{
  "id": "0001",
  "name": {
    "en": "3/4 sit-up",
    "pt": "Abdominal 3/4"
  },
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

**1,325 total exercises** distributed by:

**Body Part**:
- Upper Arms: 292
- Upper Legs: 227
- Back: 204
- Waist: 169
- Chest: 163
- Shoulders: 143
- Lower Legs: 59
- Lower Arms: 37
- Cardio: 29
- Neck: 2

**Equipment**:
- Body Weight: 325
- Dumbbell: 294
- Cable: 157
- Barbell: 155
- Leverage Machine: 81
- Band: 54
- Smith Machine: 48
- Kettlebell: 41
- And more...

---

## 📋 Summary for LLM Prompts

Use this when generating features or integrations:

> This project consumes exercise data from a remote GitHub repository via HTTP requests. The workflow is:
>
> 1. **Fetch exercises**: GET `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/data/exercises.json`
> 2. **Parse JSON**: Extract exercise records (1,325 total)
> 3. **Filter/search**: Find exercises by id, category, equipment, target, etc.
> 4. **Fetch media**: Use `exercise.image` and `exercise.gif_url` paths to construct raw GitHub URLs:
>    - Image: `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/${exercise.image}`
>    - GIF: `https://raw.githubusercontent.com/danielmaria/exercises-dataset/main/${exercise.gif_url}`
>
> Each exercise has:
> - name: object with `en` and `pt`
> - id, category, body_part, equipment, target, muscle_group, secondary_muscles
> - instruction_steps: object with language codes (en, pt) containing arrays of step strings
> - image & gif_url: relative paths (prepend raw GitHub URL prefix)
> - alternatives (optional): ids of suggested alternative exercises, best first; one direction only, never swap automatically
> - media_id, attribution, created_at metadata
>
> Example: To display an exercise, fetch the JSON, find the record, extract instruction_steps for the desired language, then fetch the media using the constructed GitHub raw URLs.

---

## 📄 License

- **Code & data**: MIT License
- **Media** (images & GIFs): © [Gym visual](https://gymvisual.com/) — redistributed with permission, except the original illustration for `5202` (Meadows row)
- See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for details
