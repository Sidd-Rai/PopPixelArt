# 🎞️ Supabase Animation Player with Pygame

This script fetches and plays animated grid-based visualizations from a [Supabase](https://supabase.com) backend using the `pygame` library. It's designed to pull an **active animation configuration** from a Supabase table and display it with dynamic theming, custom text, and timing control.

---

## 🚀 Features

- 🔐 Authenticates a user with Supabase Auth.
- 📥 Fetches animation data from a Supabase table (`animations`) for the logged-in user.
- 🎨 Customizable grid size, colors, font, and display text via Supabase.
- 🌀 Supports multiple animation frames with configurable durations.
- 🔁 Optional looping or auto-closing after one animation cycle.
- ⏱️ Retry mechanism for handling login/fetch failures.

---

## 🔧 Configuration (Supabase)

1. Sign in to your Supabase project.
2. Go to **Authentication → Users** to add or register a new user (see next section).
3. Go to **Table Editor → New Table** and create a table called `animations`.

---

## 👤 Creating a User in Supabase

To allow the script to authenticate:

1. Navigate to **Authentication → Users** in Supabase.
2. Click **"Invite"** to send a magic link (or "Add user" to register directly).
3. Provide a valid email and password, or allow self-registration in **Auth Settings**.
4. Use these credentials in the script:
   ```python
   SUPABASE_EMAIL = "USER_EMAIL"
   SUPABASE_PASSWORD = "USER_PASSWORD"
   ```
> Make sure the user exists and has verified their email (if required by your auth settings).

---

## 📊 Database Schema

### Table: `animations`

| Column Name      | Type        | Description                                                                      |
| ---------------- | ----------- | -------------------------------------------------------------------------------- |
| `id`             | `uuid` (PK) | Unique identifier for the animation entry.                                       |
| `user_id`        | `uuid` (FK) | (Optional) Reference to the user if animations are user-specific.                |
| `animation_json` | `jsonb`     | Stores the animation config: grid, frames, colors, etc.                          |
| `active`         | `boolean`   | Marks the animation as active; the script fetches the row where `active = true`. |
| `created_at`     | `timestamp` | (Optional) Timestamp of entry creation.                                          |

> ⚠️ The script fetches only the **first animation row with `active = true`**. Ensure there’s only one active row at a time.

---

### Example `animation_json` Value

```json
{
  "title": "My Cool Animation",
  "text": "Welcome!",
  "font": "consolas",
  "font_size": 28,
  "grid": {
    "width": 20,
    "height": 10,
    "cell_size": 20
  },
  "colors": {
    "bg": [0, 0, 0],
    "alive": [0, 255, 0],
    "text": [255, 255, 255]
  },
  "animation": {
    "auto_close": true,
    "frames": [
      {
        "duration": 0.5,
        "grid": [
          "0000000000",
          "0110000010",
          "0011100110"
        ]
      }
    ]
  }
}
```

---

## 🛠️ Setup

1. **Install dependencies:**
   ```bash
   pip install pygame requests
   ```

2. **Edit credentials in the script:**
   ```python
   SUPABASE_URL = "https://YOUR_PROJECT_ID.supabase.co"
   SUPABASE_API_KEY = "YOUR_PROJECT_ANON_KEY"
   SUPABASE_EMAIL = "YOUR_EMAIL"
   SUPABASE_PASSWORD = "YOUR_PASSWORD"
   ```

3. **Run the script:**
   ```bash
   python animation_player.py
   ```

---

## 🧱 Dependencies

- Python 3.x
- `pygame`
- `requests`

---

## 🧩 Customization Tips

- Update `animation_json` in Supabase to change themes, text, or animation content.
- Add logic for multiple animations or user-specific animations.
- Add dynamic theme switching or real-time animation updates.

---

## ⚠️ Notes

- Never commit your real Supabase API key or credentials to a public repository.
- Be sure `animation_json` is well-formatted JSON; malformed entries will crash the script.

---

## 📜 SQL Queries

### Table Setup:
```
create table animations (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id),
  animation_json jsonb not null,
  active boolean not null default false,
  inserted_at timestamp with time zone default now()
);
alter table animations enable row level security;
create policy "Allow read own active animations"
on animations
for select
using (
  user_id = auth.uid() and active = true
);

```
### Adding JSON
```
insert into animations (user_id,animation_json, active)
values (
    'UUID_OF_THE_USER_FROM_AUTH_TABLE   ',
  '
  {
    "grid": {
        "width": 32,
        "height": 32,
        "cell_size": 15
    },
    "colors": {
        "bg": [
            0,
            0,
            0
        ],
        "alive": [
            255,
            255,
            255
        ],
        "text": [
            255,
            0,
            0
        ]
    },
    "title": "BLAH BLAH",
    "text": "blah blah",
    "font": "consolas",
    "font_size": 24,
    "animation": {
        "auto_close": false,
        "frames": [
            {
                "duration": 0.3,
                "grid": [
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000001111111111111111100000000",
                    "00000110000000000000000011000000",
                    "00011000011111111111110000110000",
                    "00100001100000000000001100001000",
                    "01000010001111111111000100100000",
                    "01000100010000000000010000100000",
                    "10001000010000000000010000010000",
                    "10001000011111111111010000010000",
                    "10001000000000000000000000010000",
                    "10000100000000000000000000100000",
                    "01000100000000000000000000100000",
                    "01000010000000000000000001000000",
                    "00100001100000000000001100000000",
                    "00011000011111111111110000000000",
                    "00001100000000000000000000000000",
                    "00000011110000000000111100000000",
                    "00000000011111111111100000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000"
                ]
            },
            {
                "duration": 0.3,
                "grid": [
                    "00000000000000000000000000000000",
                    "00000001111111111111111100000000",
                    "00000110000000000000000011000000",
                    "00011000011111111111110000110000",
                    "00100001100000000000001100001000",
                    "01000010001111111111000100100000",
                    "01000100010000000000010000100000",
                    "10001000010000000000010000010000",
                    "10001000011111111111010000010000",
                    "10001000000000000000000000010000",
                    "10000100000000000000000000100000",
                    "01000100000000000000000000100000",
                    "01000010000000000000000001000000",
                    "00100001100000000000001100000000",
                    "00011000011111111111110000000000",
                    "00001100000000000000000000000000",
                    "00000011110000000000111100000000",
                    "00000000011111111111100000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000",
                    "00000000000000000000000000000000"
                ]
            }
        ]
    }
}
  '::jsonb,
  true
);

```


