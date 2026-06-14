from flask import Blueprint, render_template
from flask_login import login_required

inventory_bp = Blueprint('inventory', __name__, url_prefix='/inventory')

@inventory_bp.route('/')
@login_required
def index():
    return 'Inventory coming in Week 2!'
