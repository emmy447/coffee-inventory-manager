from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-key-change-later"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///coffee_inventory.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

CATEGORIES = ["Beans", "Dairy", "Syrup", "Pastries", "Cups", "Other"]

class Ingredient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(120), nullable=False)
    quantity = db.Column(db.Float, nullable=False, default=0)
    unit = db.Column(db.String(50), nullable=False)
    threshold = db.Column(db.Float, nullable=False, default=0)
    supplier = db.Column(db.String(120), nullable=True)

def validate_ingredient_form(form):
    errors = []

    name = (form.get("name") or "").strip()
    category = (form.get("category") or "").strip()
    unit = (form.get("unit") or "").strip()
    supplier = (form.get("supplier") or "").strip()

    # Required fields
    if not name:
        errors.append("Name is required.")
    if not category:
        errors.append("Category is required.")
    if not unit:
        errors.append("Unit is required.")

    # Numeric fields
    def parse_nonnegative_float(value, field_name):
        try:
            num = float(value)
        except (TypeError, ValueError):
            errors.append(f"{field_name} must be a number.")
            return None
        if num < 0:
            errors.append(f"{field_name} cannot be negative.")
            return None
        return num

    quantity = parse_nonnegative_float(form.get("quantity"), "Quantity")
    threshold = parse_nonnegative_float(form.get("threshold"), "Threshold")

    return errors, name, category, quantity, unit, threshold, supplier

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/inventory")
def inventory():
    low_stock = request.args.get("low_stock")
    category = request.args.get("category")

    print("LOW STOCK", low_stock)
    print("CATEGORY:", category)

    query = Ingredient.query

    if low_stock == "1":
        query = query.filter(Ingredient.quantity <= Ingredient.threshold)
    if category:
        query = query.filter(Ingredient.category == category)

    ingredients = query.order_by(Ingredient.id.desc()).all()
    return render_template("inventory.html", ingredients=ingredients, low_stock=low_stock, selected_category = category, categories=CATEGORIES)

@app.route("/inventory/add", methods=["GET", "POST"])
def add_ingredient():
    if request.method == "POST":
        errors, name, category, quantity, unit, threshold, supplier = validate_ingredient_form(request.form)

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("add_ingredient.html")  # re-show form

        ingredient = Ingredient(
            name=name,
            category=category,
            quantity=quantity,
            unit=unit,
            threshold=threshold,
            supplier=supplier,
        )
        db.session.add(ingredient)
        db.session.commit()
        flash("Ingredient added!", "success")
        return redirect(url_for("inventory"))
    
    return render_template("add_ingredient.html", categories=CATEGORIES)

@app.route("/inventory/delete/<int:item_id>", methods=["POST"])
def delete_ingredient(item_id):
    item = Ingredient.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for("inventory"))

@app.route("/inventory/edit/<int:item_id>", methods=["GET", "POST"])
def edit_ingredient(item_id):
    item = Ingredient.query.get_or_404(item_id)

    if request.method == "POST":
        errors, name, category, quantity, unit, threshold, supplier = validate_ingredient_form(request.form)

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("edit_ingredient.html", item=item)

        item.name = name
        item.category = category
        item.quantity = quantity
        item.unit = unit
        item.threshold = threshold
        item.supplier = supplier

        db.session.commit()
        flash("Changes saved!", "success")
        return redirect(url_for("inventory"))

    return render_template("edit_ingredient.html", item=item, categories=CATEGORIES)

if __name__ == "__main__":
    # Creating tables for the first time when opening the app
    with app.app_context():
        db.create_all()
    app.run(debug=True)