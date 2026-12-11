from pyscript import document

    def render_message(html_content: str, alert_type: str = "info") -> None:
        """Display formatted feedback inside the Bootstrap output box."""
        output_box = document.querySelector("#output-box")
        output_box.className = f"mt-4 alert alert-{alert_type} mb-0"
        output_box.innerHTML = html_content

    def calculate_total(event=None) -> None:
        """Read price and quantity, validate inputs, apply discounts, and show total."""
        price_raw = document.querySelector("#price-input").value.strip()
        quantity_raw = document.querySelector("#quantity-input").value.strip()

        # Convert price to float and quantity to int; catch non-numeric inputs
        try:
            price = float(price_raw)
            quantity = int(quantity_raw)
        except ValueError:
            print("Please enter numbers only.")
            render_message(
                "<strong>Error:</strong> Please enter numbers only.",
                alert_type="danger",
            )
            return

        # Quantity must be at least 1
        if quantity <= 0:
            print("Quantity must be at least 1.")
            render_message(
                "<strong>Invalid Quantity:</strong> Quantity must be at least 1.",
                alert_type="warning",
            )
            return

        # Compute raw subtotal before discounts
        subtotal = price * quantity

        # Apply discount tiers: >= 200 gets 10% off, >= 100 gets 5% off, else 0%
        if subtotal >= 200:
            discount_rate = 0.10
            discount_label = "10% discount applied"
        elif subtotal >= 100:
            discount_rate = 0.05
            discount_label = "5% discount applied"
        else:
            discount_rate = 0.0
            discount_label = "No discount"

        # Calculate final total and round to 2 decimal places
        final_total = round(subtotal * (1 - discount_rate), 2)

        # Print to browser console / PyScript terminal as well as displaying on page
        print(f"Total: {final_total}")
        render_message(
            f"""
            <div class="d-flex justify-content-between align-items-center mb-1">
                <span class="fw-semibold">Final Total</span>
                <span class="badge bg-dark discount-badge">{discount_label}</span>
            </div>
            <div class="fs-3 fw-bold">{final_total}</div>
            """,
            alert_type="success",
        )
  </script>
</body>
</html>
