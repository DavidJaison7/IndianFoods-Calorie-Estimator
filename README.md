# 🍛 IndianFoods Calorie Estimator

> **Most food calorie apps know what a cheeseburger is — they have no clue what *Litti Chokha*, *Pootharekulu*, or *Makki di Roti* is. So I built one that actually gets Indian food.**

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow%2FKeras-CNN-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white)
![Classes](https://img.shields.io/badge/Indian%20Dishes-80%20Classes-138808?style=for-the-badge)

Snap a photo of your plate, upload it, and let a custom **Deep Learning CNN** identify the Indian dish, estimate its **calories (per 100g)**, break down the **macros (Protein / Carbs / Fats)**, and even build you a **personalized daily Indian meal plan** based on your body metrics.

---

## 🔥 Why This Repo Exists

Generic food classifiers trained on Western datasets completely fall apart the moment you put *Dal Makhani*, *Adhirasam*, *Kuzhi Paniyaram*, or *Ras Malai* in front of them.

This project is built **exclusively for Indian cuisine** — covering **80 diverse dishes** spanning North Indian curries, South Indian tiffins, East Indian sweets, street food, rotis, biryanis, and festive desserts.

---

## ✨ What It Can Do

### 1. 📸 Snap & Predict (`/predict`)
- Upload an image of any supported Indian dish through the Flask web UI (with live image preview).
- A trained Keras CNN (`indian_food_classifier(2).h5`) classifies the image across **80 Indian food categories**.
- Instantly displays:
  - **Predicted Dish Name**
  - **Estimated Calories** (`kcal per 100g`)
  - **Macronutrient Breakdown** (`Proteins`, `Carbs`, and `Fats` in grams, modeled at a `15% / 55% / 30%` split)

### 2. 🥗 Smart Daily Meal Planner (`/mealplanner`)
- Enter your **Age, Gender, Height, Weight, and Activity Level** (`Sedentary` → `Very Active`).
- Calculates your **BMR** (Harris-Benedict equation) and **TDEE** (Total Daily Energy Expenditure).
- Generates a full-day meal plan tailored to your daily calorie target across:
  - **Breakfast** (`25%`)
  - **Lunch** (`35%`)
  - **Dinner** (`30%`)
  - **Snacks** (`10%`)
- Includes everyday Indian staples like *Poha*, *Idli with Sambar*, *Masala Dosa*, *Aloo Paratha*, *Rajma Chawal*, *Palak Paneer*, *Chicken Biryani*, *Pav Bhaji*, and *Samosa*.

---

## 🧠 Under the Hood (Deep Learning Architecture)

The classifier is a **Convolutional Neural Network (CNN)** built with TensorFlow/Keras in [`ML code.txt`](ML%20code.txt) and served via [`app.py`](app.py):

- **Input Preprocessing:** Resized to `224 × 224 × 3`, pixel values normalized to `[0, 1]`
- **Feature Extraction:**
  - `Conv2D(32, 3×3, relu)` → `MaxPooling2D(2×2)`
  - `Conv2D(64, 3×3, relu)` → `MaxPooling2D(2×2)`
  - `Conv2D(128, 3×3, relu)` → `MaxPooling2D(2×2)`
- **Classification Head:**
  - `Flatten()` → `Dense(128, relu)` → `Dropout(0.5)` → `Dense(80, softmax)`
- **Training Setup:** `Adam` optimizer, `categorical_crossentropy` loss, `30` epochs on an `80/20` train/validation split (`3,200` train / `800` validation images).

---

## 🍽️ All 80 Supported Indian Dishes

<details>
<summary><b>Click to view the full list of 80 Indian food classes</b></summary>

| | | | |
|---|---|---|---|
| `adhirasam` | `aloo_gobi` | `aloo_matar` | `aloo_methi` |
| `aloo_shimla_mirch` | `aloo_tikki` | `anarsa` | `ariselu` |
| `bandar_laddu` | `basundi` | `bhatura` | `bhindi_masala` |
| `biryani` | `boondi` | `butter_chicken` | `chak_hao_kheer` |
| `cham_cham` | `chana_masala` | `chapati` | `chhena_kheeri` |
| `chicken_razala` | `chicken_tikka` | `chicken_tikka_masala` | `chikki` |
| `daal_baati_churma` | `daal_puri` | `dal_makhani` | `dal_tadka` |
| `dharwad_pedha` | `doodhpak` | `double_ka_meetha` | `dum_aloo` |
| `gajar_ka_halwa` | `gavvalu` | `ghevar` | `gulab_jamun` |
| `imarti` | `jalebi` | `kachori` | `kadai_paneer` |
| `kadhi_pakoda` | `kajjikaya` | `kakinada_khaja` | `kalakand` |
| `karela_bharta` | `kofta` | `kuzhi_paniyaram` | `lassi` |
| `ledikeni` | `litti_chokha` | `lyangcha` | `maach_jhol` |
| `makki_di_roti_sarson_da_saag` | `malapua` | `misi_roti` | `misti_doi` |
| `modak` | `mysore_pak` | `naan` | `navrattan_korma` |
| `palak_paneer` | `paneer_butter_masala` | `phirni` | `pithe` |
| `poha` | `poornalu` | `pootharekulu` | `qubani_ka_meetha` |
| `rabri` | `ras_malai` | `rasgulla` | `sandesh` |
| `shankarpali` | `sheer_korma` | `sheera` | `shrikhand` |
| `sohan_halwa` | `sohan_papdi` | `sutar_feni` | `unni_appam` |

</details>

---

## 📁 Project Structure

```text
├── app.py                                              # Flask app: /predict & /mealplanner routes
├── indian_food_classifier(2).h5                        # Trained 80-class CNN model (tracked via Git LFS)
├── ML code.txt                                         # CNN training, evaluation & notebook test script
├── List of Indian Foods.txt                            # Complete list of the 80 food classes
├── Food-Image-Classification-and-Calorie-Estimation.pptx  # Project presentation deck
├── requirements.txt                                    # Python dependencies
├── static/
│   ├── styles.css                                      # UI styling
│   └── Indian Food Images/                             # Upload folder (dataset excluded from git)
└── templates/
    ├── index.html                                      # Image upload & calorie prediction UI
    └── mealplanner.html                                # BMR/TDEE personalized meal planner UI
```

---

## 🚀 Quick Start (Run It Locally)

> **Note:** The trained model (`indian_food_classifier(2).h5`) is stored using **Git LFS**, so make sure Git LFS is installed before cloning so the model weights download properly.

```bash
# 1. Install Git LFS (one-time setup)
git lfs install

# 2. Clone the repository
git clone https://github.com/DavidJaison7/IndianFoods-Calorie-Estimator.git
cd IndianFoods-Calorie-Estimator

# 3. Create a virtual environment & install dependencies
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt

# 4. Run the Flask app
python app.py
```

Open **`http://127.0.0.1:5000`** in your browser, upload an Indian food photo, and see it in action!

---

## 🛠️ Tech Stack

- **Deep Learning:** TensorFlow / Keras (`Sequential` CNN)
- **Backend:** Python, Flask, NumPy, Pillow
- **Frontend:** HTML5, CSS3, Jinja2 Templates
- **Extras Included:** Full project presentation ([`Food-Image-Classification-and-Calorie-Estimation.pptx`](Food-Image-Classification-and-Calorie-Estimation.pptx)) & training code ([`ML code.txt`](ML%20code.txt))

---

<p align="center">
  If you found this useful (or if it finally recognized your favorite biryani), drop a ⭐ on the repo!
</p>
