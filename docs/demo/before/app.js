(function () {
  "use strict";

  const form = document.getElementById("checkout");
  const errors = document.getElementById("errors");
  const done = document.getElementById("done");

  const rules = {
    email: [(v) => /.+@.+\..+/.test(v), "Enter a valid email address."],
    first: [(v) => v.trim() !== "", "First name is required."],
    last: [(v) => v.trim() !== "", "Last name is required."],
    address: [(v) => v.trim() !== "", "Street address is required."],
    city: [(v) => v.trim() !== "", "City is required."],
    postal: [(v) => /^[A-Za-z0-9 -]{3,10}$/.test(v), "Postal code is not valid."],
    card: [(v) => v.replace(/\s/g, "").length >= 15, "Card number is not valid."],
    expiry: [(v) => /^\d{2}\s?\/\s?\d{2}$/.test(v), "Expiry date is not valid."],
    cvc: [(v) => /^\d{3,4}$/.test(v), "CVC is not valid."],
  };

  document.getElementById("place-order").addEventListener("click", (event) => {
    event.preventDefault();
    const problems = Object.entries(rules)
      .filter(([name, [ok]]) => !ok(form.elements[name].value))
      .map(([, [, message]]) => message);

    if (problems.length) {
      errors.innerHTML = "Please fix the following:<ul>" + problems.map((p) => `<li>${p}</li>`).join("") + "</ul>";
      errors.hidden = false;
      window.scrollTo({ top: 0, behavior: "smooth" });
      return;
    }

    errors.hidden = true;
    form.hidden = true;
    done.hidden = false;
    done.textContent = "Order placed. Your card was charged $60.50 ($48.50 + $12.00 shipping).";
  });

  document.getElementById("cancel-order").addEventListener("click", () => {
    form.reset();
    errors.hidden = true;
    done.hidden = false;
    done.textContent = "Your order was cancelled and your cart has been emptied.";
  });
})();
