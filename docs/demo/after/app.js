(function () {
  "use strict";

  const form = document.getElementById("checkout");
  const pay = document.getElementById("pay");
  const done = document.getElementById("done");

  const rules = {
    email: [(v) => /.+@.+\..+/.test(v), "Enter an email address like name@example.com."],
    first: [(v) => v.trim() !== "", "Enter your first name."],
    last: [(v) => v.trim() !== "", "Enter your last name."],
    address: [(v) => v.trim() !== "", "Enter your street and house number."],
    city: [(v) => v.trim() !== "", "Enter your city."],
    postal: [(v) => /^[A-Za-z0-9 -]{3,10}$/.test(v), "Enter a postal code of 3 to 10 letters or digits."],
    card: [(v) => v.replace(/\s/g, "").length >= 15, "Enter the full card number, 15 or 16 digits."],
    expiry: [(v) => /^\d{2}\s?\/\s?\d{2}$/.test(v), "Enter the expiry date as MM / YY."],
    cvc: [(v) => /^\d{3,4}$/.test(v), "Enter the 3 or 4 digit security code."],
  };

  function setError(name, message) {
    const input = form.elements[name];
    const error = document.getElementById(name + "-error");
    if (message) {
      input.setAttribute("aria-invalid", "true");
      error.textContent = message;
      error.hidden = false;
    } else {
      input.removeAttribute("aria-invalid");
      error.textContent = "";
      error.hidden = true;
    }
  }

  // Once a field is flagged, re-check it while the shopper corrects it.
  form.addEventListener("input", (event) => {
    const name = event.target.name;
    if (rules[name] && event.target.getAttribute("aria-invalid") === "true") {
      const [ok, message] = rules[name];
      setError(name, ok(event.target.value) ? "" : message);
    }
  });

  let submitting = false;

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (submitting) return;

    let firstInvalid = null;
    for (const [name, [ok, message]] of Object.entries(rules)) {
      const valid = ok(form.elements[name].value);
      setError(name, valid ? "" : message);
      if (!valid && !firstInvalid) firstInvalid = form.elements[name];
    }
    if (firstInvalid) {
      firstInvalid.focus();
      return;
    }

    // One charge per order: block a second press while paying.
    submitting = true;
    pay.setAttribute("aria-disabled", "true");
    pay.textContent = "Paying $60.50…";

    // Stand-in for the payment request.
    setTimeout(() => {
      document.getElementById("done-email").textContent = form.elements.email.value;
      form.hidden = true;
      document.getElementById("back").hidden = true;
      done.hidden = false;
      done.focus();
    }, 600);
  });
})();
