import "./mainContent.css";
import { useState } from "react";

export default function MainContent() {
  const ingredients = [
    "Chicken breasts",
    "Most of the spices",
    "Olive Oil",
    "Heavy cream",
    "Chicken Broth",
    "Parmesan cheese",
    "Spinach",
  ];

  const [item, setItem] = useState("");
  const [items, setItems] = useState(ingredients);

  const doSomething = () => {
    if (!item.trim()) return;
    setItems([...items, item]);
    setItem("");
  };

  const [recipe, setRecipe] = useState("");
  const [loading, setLoading] = useState(false);

  const getRecipe = async () => {
    setLoading(true);

    // Your code here:
    // 1. Use fetch() to send POST request to Flask
    try {
      const response = await fetch("http://127.0.0.1:5000/generate-recipe", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ ingredients: items }),
      });
      const result = await response.json();
      setRecipe(result.recipe);
      console.log("Success", result);
    } catch (err) {
      console.log("Error", err);
    }
    // 2. Send the 'items' array as JSON
    // 3. Get the response
    // 4. Update the recipe state

    setLoading(false);
  };

  const listOfIngredients = items.map((ingredient) => {
    return <li key={ingredient}>{ingredient}</li>;
  });
  return (
    <div className="mainContent">
      <nav className="one">
        <input
          type="text"
          onChange={(e) => {
            setItem(e.target.value);
          }}
          value={item}
        />
        <button onClick={doSomething}>+ Add ingrediant</button>
      </nav>
      <nav className="two">
        <span>Ingredients on hand:</span>
        <ul>{listOfIngredients}</ul>
      </nav>
      <nav className="three">
        <li className="listOne">
          <span>Ready for a recipe</span>
        </li>
        <li className="listTwo">
          <span>Generate a recipe from your list of ingredients</span>
          <button onClick={getRecipe}>Get a recipe</button>
        </li>
      </nav>
      <section>
        <pre>
          {loading ? (
            <span className="loading">
              <span></span>
              <span></span>
              <span></span>
            </span>
          ) : (
            recipe
          )}
        </pre>
      </section>
    </div>
  );
}
