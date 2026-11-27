from flask import Flask, render_template, request, redirect, url_for
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array, load_img
import numpy as np
import os
import random

app = Flask(__name__)
model = load_model('indian_food_classifier(2).h5')

class_names = [
    'adhirasam', 'aloo_gobi', 'aloo_matar', 'aloo_methi', 'aloo_shimla_mirch', 'aloo_tikki',
    'anarsa', 'ariselu', 'bandar_laddu', 'basundi', 'bhatura', 'bhindi_masala', 'biryani', 'boondi',
    'butter_chicken', 'chak_hao_kheer', 'cham_cham', 'chana_masala', 'chapati', 'chhena_kheeri',
    'chicken_razala', 'chicken_tikka', 'chicken_tikka_masala', 'chikki', 'daal_baati_churma',
    'daal_puri', 'dal_makhani', 'dal_tadka', 'dharwad_pedha', 'doodhpak', 'double_ka_meetha',
    'dum_aloo', 'gajar_ka_halwa', 'gavvalu', 'ghevar', 'gulab_jamun', 'imarti', 'jalebi', 'kachori',
    'kadai_paneer', 'kadhi_pakoda', 'kajjikaya', 'kakinada_khaja', 'kalakand', 'karela_bharta',
    'kofta', 'kuzhi_paniyaram', 'lassi', 'ledikeni', 'litti_chokha', 'lyangcha', 'maach_jhol',
    'makki_di_roti_sarson_da_saag', 'malapua', 'misi_roti', 'misti_doi', 'modak', 'mysore_pak',
    'naan', 'navrattan_korma', 'palak_paneer', 'paneer_butter_masala', 'phirni', 'pithe', 'poha',
    'poornalu', 'pootharekulu', 'qubani_ka_meetha', 'rabri', 'ras_malai', 'rasgulla', 'sandesh',
    'shankarpali', 'sheer_korma', 'sheera', 'shrikhand', 'sohan_halwa', 'sohan_papdi', 'sutar_feni',
    'unni_appam'
]

# Predefined calorie values for each class
calorie_values = {
    'adhirasam': 250,
    'aloo_gobi': 150,
    'aloo_matar': 180,
    'aloo_methi': 160,
    'aloo_shimla_mirch': 140,
    'aloo_tikki': 120,
    'anarsa': 200,
    'ariselu': 220,
    'bandar_laddu': 300,
    'basundi': 250,
    'bhatura': 180,
    'bhindi_masala': 160,
    'biryani': 300,
    'boondi': 120,
    'butter_chicken': 350,
    'chak_hao_kheer': 200,
    'cham_cham': 180,
    'chana_masala': 220,
    'chapati': 70,
    'chhena_kheeri': 280,
    'chicken_razala': 320,
    'chicken_tikka': 300,
    'chicken_tikka_masala': 350,
    'chikki': 150,
    'daal_baati_churma': 320,
    'daal_puri': 200,
    'dal_makhani': 250,
    'dal_tadka': 230,
    'dharwad_pedha': 180,
    'doodhpak': 200,
    'double_ka_meetha': 280,
    'dum_aloo': 220,
    'gajar_ka_halwa': 300,
    'gavvalu': 180,
    'ghevar': 250,
    'gulab_jamun': 250,
    'imarti': 200,
    'jalebi': 220,
    'kachori': 180,
    'kadai_paneer': 280,
    'kadhi_pakoda': 200,
    'kajjikaya': 220,
    'kakinada_khaja': 180,
    'kalakand': 240,
    'karela_bharta': 150,
    'kofta': 200,
    'kuzhi_paniyaram': 160,
    'lassi': 120,
    'ledikeni': 250,
    'litti_chokha': 280,
    'lyangcha': 220,
    'maach_jhol': 300,
    'makki_di_roti_sarson_da_saag': 220,
    'malapua': 180,
    'misi_roti': 150,
    'misti_doi': 160,
    'modak': 200,
    'mysore_pak': 300,
    'naan': 180,
    'navrattan_korma': 250,
    'palak_paneer': 280,
    'paneer_butter_masala': 300,
    'phirni': 200,
    'pithe': 220,
    'poha': 150,
    'poornalu': 180,
    'pootharekulu': 200,
    'qubani_ka_meetha': 250,
    'rabri': 220,
    'ras_malai': 280,
    'rasgulla': 200,
    'sandesh': 180,
    'shankarpali': 160,
    'sheer_korma': 250,
    'sheera': 180,
    'shrikhand': 200,
    'sohan_halwa': 220,
    'sohan_papdi': 180,
    'sutar_feni': 250,
    'unni_appam': 160
}

# Expanded Indian food dataset with calorie values
meals = {
    'breakfast': [
        ('Oatmeal with fruits', 250),
        ('Scrambled eggs and toast', 300),
        ('Smoothie bowl', 350),
        ('Poha', 250),
        ('Upma', 300),
        ('Dhokla', 200),
        ('Idli with sambar', 350),
        ('Aloo paratha with yogurt', 400),
        ('Masala dosa', 450),
        ('Puri bhaji', 500),
        ('Besan chilla with chutney', 200),
        ('Methi thepla', 350),
        ('Vegetable sandwich', 300),
        ('Moong dal chilla', 250),
        ('Stuffed paratha', 400),
        ('Sprouts salad', 150),
        ('Banana pancake', 350),
        ('Vegetable poha', 300),
        ('Sooji halwa', 400),
        ('Egg bhurji with toast', 350)
    ],
    'lunch': [
        ('Grilled chicken with rice', 500),
        ('Paneer curry with rice', 550),
        ('Salad with quinoa', 400),
        ('Chole bhature', 600),
        ('Rajma with rice', 500),
        ('Dal tadka with roti', 400),
        ('Vegetable biryani', 550),
        ('Fish curry with rice', 600),
        ('Palak paneer with roti', 500),
        ('Chicken tikka with salad', 500),
        ('Aloo gobi with paratha', 450),
        ('Bhindi masala with roti', 400),
        ('Baingan bharta with rice', 450),
        ('Kadhi chawal', 500),
        ('Mixed vegetable curry with naan', 500),
        ('Chicken biryani', 700),
        ('Paneer butter masala with rice', 650),
        ('Lentil soup with bread', 350),
        ('Mutton curry with rice', 750),
        ('Tofu stir-fry with rice', 500)
    ],
    'dinner': [
        ('Vegetable stir-fry with quinoa', 450),
        ('Chicken soup with bread', 400),
        ('Pasta with tomato sauce', 500),
        ('Grilled fish with steamed vegetables', 600),
        ('Vegetable korma with naan', 550),
        ('Pav bhaji', 600),
        ('Paneer butter masala with rice', 700),
        ('Dal makhani with naan', 500),
        ('Egg curry with rice', 550),
        ('Mixed vegetable curry with roti', 500),
        ('Aloo matar with chapati', 400),
        ('Mushroom masala with roti', 450),
        ('Methi malai paneer with naan', 600),
        ('Roti with aloo palak', 400),
        ('Stuffed bell pepper with rice', 500),
        ('Lauki kofta with chapati', 500),
        ('Chicken stew with rice', 550),
        ('Roti with vegetable stew', 400),
        ('Paneer bhurji with rice', 450),
        ('Gobi paratha with curd', 400)
    ],
    'snacks': [
        ('Fruit salad', 150),
        ('Yogurt with nuts', 200),
        ('Protein bar', 250),
        ('Paneer tikka', 250),
        ('Samosa', 300),
        ('Aloo tikki', 250),
        ('Chaat', 200),
        ('Kachori', 250),
        ('Vegetable pakora', 200),
        ('Bhel puri', 150),
        ('Corn chaat', 150),
        ('Masala peanuts', 200),
        ('Hummus with vegetable sticks', 200),
        ('Roasted chana', 100),
        ('Veg cutlet', 250),
        ('Apple with peanut butter', 150),
        ('Sev puri', 180),
        ('Chivda mix', 150),
        ('Grilled cheese sandwich', 300),
        ('Egg sandwich', 250)
    ]
}

UPLOAD_FOLDER = 'static/Indian Food Images/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def preprocess_image(image_path):
    img = load_img(image_path, target_size=(224, 224))
    img_array = img_to_array(img) / 255.0
    return np.expand_dims(img_array, axis=0)

def calculate_bmr(gender, age, height, weight):
    if gender == 'male':
        return 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
    return 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)

def calculate_tdee(bmr, activity_level):
    activity_factors = {
        'sedentary': 1.2, 'light': 1.375, 'moderate': 1.55, 'active': 1.725, 'very active': 1.9
    }
    return bmr * activity_factors[activity_level]

def meal_planner(calorie_goal):
    meal_distribution = {'breakfast': 0.25, 'lunch': 0.35, 'dinner': 0.3, 'snacks': 0.1}
    return {meal: random.choice([m for m in meals[meal] if m[1] <= calorie_goal * perc])
            for meal, perc in meal_distribution.items()}

# New function to calculate macronutrient breakdown
def calculate_macros(calories):
    proteins = round((calories * 0.15) / 4, 2)
    carbs = round((calories * 0.55) / 4, 2)
    fats = round((calories * 0.30) / 9, 2)
    return proteins, carbs, fats

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    if file and file.filename:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        img_array = preprocess_image(filepath)
        predictions = model.predict(img_array)
        predicted_class = class_names[np.argmax(predictions)]
        calorie_value = calorie_values.get(predicted_class, None)
        
        # Calculate macronutrient breakdown if calorie value is available
        macros = None
        if isinstance(calorie_value, int):
            macros = calculate_macros(calorie_value)
        
        return render_template('index.html', prediction=predicted_class, calories=calorie_value, 
                               macros=macros, image_url=filepath)
    return redirect(request.url)

@app.route('/mealplanner', methods=['GET', 'POST'])
def meal_planner_route():
    if request.method == 'POST':
        user_data = {
            'name': request.form.get('name'),
            'age': int(request.form.get('age')),
            'gender': request.form.get('gender').lower(),
            'height': float(request.form.get('height')),
            'weight': float(request.form.get('weight')),
            'activity_level': request.form.get('activity_level').lower()
        }

        bmr = calculate_bmr(user_data['gender'], user_data['age'], user_data['height'], user_data['weight'])
        tdee = calculate_tdee(bmr, user_data['activity_level'])
        meal_plan = meal_planner(tdee)

        # Optionally calculate macros for the overall calorie goal
        macros_goal = calculate_macros(round(tdee)) if isinstance(tdee, (int, float)) else None

        print(meal_plan)  # Debugging to check structure
        return render_template('mealplanner.html', meal_plan=meal_plan, name=user_data['name'], 
                               calorie_goal=round(tdee), macros_goal=macros_goal)

    return render_template('mealplanner.html')  # For GET requests

if __name__ == "__main__":
    app.run(debug=True)
