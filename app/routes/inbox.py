from flask import Blueprint, render_template
from flask_login import login_required

inbox_bp = Blueprint('inbox', __name__, url_prefix='/inbox')

@inbox_bp.route('/')
@login_required
def index():
    return 'Inbox coming in Week 5!'
