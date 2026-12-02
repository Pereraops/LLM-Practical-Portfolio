# Lab 02: AI in Everyday Challenges – Group 3: Food Waster

## 1. Laboratory Overview

- **Module:** PUSL 3205 – Large Language Models and Generative AI
- **Laboratory:** Lab 02 – AI in Everyday Challenges
- **Group:** Group 3 – The Food Waster
- **Product Name:** FoodLoop
- **Application Area:** Food Management and Waste Reduction

## 2. Problem Statement

Students and households sometimes purchase more food than they can consume, forget food stored in their refrigerators, or discard leftovers because they do not know how to use them.

FoodLoop addresses this challenge by helping users manage their food inventory, monitor food usage, reduce waste, and share suitable surplus food with others.

## 3. Product Concept – FoodLoop

FoodLoop is a mobile-first food management application concept designed to help users track what they buy, use, and waste.

It provides food inventory management, expiry reminders, recipe suggestions, food usage tracking, waste insights, and a surplus food marketplace.

## 4. Key Features

- **Food Inventory Management:** Add food items with quantities, categories, purchase dates, and best-before dates.
- **Food Usage and Waste Tracking:** Record the amount of food used or wasted and update the remaining quantity.
- **Expiry Reminders:** Identify food items that need to be consumed soon.
- **Recipe Suggestions:** Display recipe ideas based on available ingredients.
- **Food Insights:** Review food usage and waste records and receive simple next-purchase suggestions.
- **Surplus Food Marketplace:** Create listings for suitable excess food to share or sell affordably.
- **CSV Export:** Export recorded food purchase, usage, and waste information.

## 5. Target Users

- University students living away from home.
- Individuals and families who want to manage household food.
- People interested in reducing food waste.
- Students looking for affordable surplus food.

## 6. Technologies Used

- HTML5
- CSS3
- JavaScript
- Browser Local Storage

The prototype demonstrates the proposed application through a responsive, mobile-first interface. Its data is stored locally in the user's browser.

## 7. AI and LLM Integration Concept

AI and machine learning are proposed as part of the FoodLoop product concept.

| AI component | Proposed purpose |
|---|---|
| Food recognition | Identify food items using images, OCR, or barcode information. |
| Random Forest Regressor | Predict potential food waste using purchase, usage, and waste history. |
| Recommendation engine | Suggest suitable purchase quantities based on predicted waste. |
| LLM recipe assistant | Generate recipe suggestions using available ingredients. |

**Note:** These are proposed AI capabilities. The current prototype uses built-in recipe suggestions and simple rule-based purchase estimates. A connected LLM and trained machine-learning model have not yet been implemented.

## 8. How to Run the Prototype

1. Open the `prototype` folder.
2. Locate the `index.html` file.
3. Double-click `index.html` to open it in a modern web browser.
4. Alternatively, use Visual Studio Code with the Live Server extension.
5. Explore the Home, Food, Recipes, Share, and Insights sections.
6. Add food items and test the usage, waste, reminder, and marketplace features.

**Important:** The prototype stores information in the browser's Local Storage on the current device. It does not use a cloud database or shared user accounts.

## 9. Prototype Screenshots and Evaluation

The following screenshots demonstrate the main application features and their observed behaviour.

### 9.1 Home Dashboard

![FoodLoop Home Dashboard](../screenshots/01-home.png)

**Evaluation:** The dashboard displays the food inventory summary, items that need to be used soon, and an overview of available food. It provides quick access to the main application features.

### 9.2 Add Food

![Add Food Interface](../screenshots/02-add-food.png)

**Evaluation:** Users can enter food names, quantities, units, categories, purchase dates, and best-before dates. The interface also allows users to select a food photo.

### 9.3 Food Inventory

![Food Inventory](../screenshots/03-inventory.png)

**Evaluation:** The inventory displays stored food items with their available quantities and expiry information. Users can search, filter, and record food as used or wasted.

### 9.4 Recipe Suggestions

![Recipe Suggestions](../screenshots/04-recipes.png)

**Evaluation:** The application displays built-in recipe ideas based on ingredients available in the inventory. This encourages users to make use of existing food.

### 9.5 Recipe Instructions

![Recipe Instructions](../screenshots/05-recipes-steps.png)

**Evaluation:** Users can open a recipe to view its ingredients and preparation steps. This helps them understand how available ingredients can be used.

### 9.6 Surplus Food Marketplace

![Surplus Food Marketplace](../screenshots/06-marketplace.png)

**Evaluation:** The marketplace displays sample community food listings with quantities, prices, conditions, and pickup information. Users can explore available surplus food.

### 9.7 Share Surplus Food

![Share Surplus Food](../screenshots/07_surplus-foods.png)

**Evaluation:** Users can select food from their inventory, specify the quantity and price, and create a local marketplace listing. Listed quantities are reserved from the available inventory.

### 9.8 Food Insights

![Food Insights Dashboard](../screenshots/08-insights.png)

**Evaluation:** The insights section summarises recorded food usage and waste. It also provides simple purchase suggestions based on completed purchase records and supports CSV export.

### 9.9 Expiry Reminders

![Food Expiry Reminders](../screenshots/09-reminders.png)

**Evaluation:** The reminders section identifies food items approaching their best-before dates. It helps users prioritise food that should be consumed soon.

## 10. Overall Evaluation

The prototype demonstrates the main FoodLoop workflow, from recording food purchases to tracking usage, identifying potential waste, and sharing suitable surplus food.

| Evaluation area | Observation |
|---|---|
| User interface | The mobile-first design provides clear navigation and organised sections. |
| Inventory management | Food items and their remaining quantities can be recorded and updated. |
| Waste tracking | Users can record consumed and wasted quantities. |
| Reminders | Upcoming best-before dates can be identified within the application. |
| Recipe suggestions | Built-in recipes are displayed when matching ingredients are available. |
| Marketplace | Users can create and manage sample surplus food listings locally. |
| Insights | Recorded data can be reviewed and exported as a CSV file. |

## 11. Observations and Limitations

### Observations

- Maintaining a food inventory helps users understand what is available before purchasing more food.
- Best-before reminders can encourage users to consume food before it is forgotten.
- Recording food usage and waste provides useful information for future purchasing decisions.
- Recipe suggestions can encourage users to use ingredients already available.
- A surplus marketplace can provide another option for suitable excess food.

### Limitations

- The prototype stores data locally and does not support cloud synchronisation or shared accounts.
- Automatic food image recognition is not connected.
- Recipe suggestions use predefined examples rather than a connected LLM.
- Purchase recommendations use simple rule-based calculations rather than a trained Random Forest model.
- Marketplace interactions are demonstrations and do not connect real buyers and sellers.
- Scheduled push notifications are not implemented.

## 12. Learning Outcomes
Through this laboratory activity, we learned to:
- Understand how LLMs can support product ideation and problem-solving.
- Develop a product concept to address a real-world problem.
- Identify target users and define key product features.
- Design a visual prototype of the proposed application.
- Explore how AI and machine learning can help reduce food waste.

## 13. Project Structure and File Descriptions

| File / Folder | Description |
|---|---|
| `README.md` | Main documentation covering the laboratory activity, product concept, evaluation, screenshots, and observations. |
| `presentation/` | Contains the group's FoodLoop PowerPoint presentation. |
| `prototype/` | Contains the web application and its running instructions. |
| `prototype/index.html` | Main application file containing the HTML, CSS, and JavaScript implementation. |
| `prototype/README.md` | Explains the prototype's features, how to run it, and its limitations. |
| `screenshots/` | Contains nine screenshots demonstrating the application's interface and functionality. |

## 14. Conclusion

FoodLoop demonstrates how an everyday challenge such as unnecessary food waste can be addressed through a digital product concept. The prototype provides a practical demonstration of food management, usage tracking, expiry reminders, recipe suggestions, and surplus sharing.

The activity also helped us understand how LLMs and other AI techniques can contribute to product development and real-world problem-solving.

---
