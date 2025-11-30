from flask import Blueprint, render_template, jsonify
from models import Transaction
from flask_login import login_required, current_user
from datetime import datetime
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__, template_folder='../templates', url_prefix='/dashboard')

@dashboard_bp.route('/')
@login_required
def index():
    txs = Transaction.query.filter_by(user_id=current_user.id).order_by(Transaction.date.desc()).all()

    total_entradas = sum(t.amount for t in txs if t.type == 'entrada')
    total_gastos = sum(t.amount for t in txs if t.type == 'gasto')
    total_investimentos = sum(t.amount for t in txs if t.type == 'investimento')
    saldo = total_entradas - total_gastos - total_investimentos

    # prepare data for chart: aggregation per month (last 6 months)
    data = []
    today = datetime.utcnow()
    months = []
    for i in range(5, -1, -1):
        m = (today.month - i - 1) % 12 + 1
        y = today.year + ((today.month - i - 1) // 12)
        months.append((y, m))

    chart_labels = []
    entradas_data = []
    gastos_data = []
    for y, m in months:
        label = f"{y}-{m:02d}"
        chart_labels.append(label)
        month_sum_entrada = sum(t.amount for t in txs if t.type=='entrada' and t.date.year==y and t.date.month==m)
        month_sum_gasto = sum(t.amount for t in txs if t.type=='gasto' and t.date.year==y and t.date.month==m)
        entradas_data.append(round(month_sum_entrada,2))
        gastos_data.append(round(month_sum_gasto,2))

    return render_template('dashboard.html',
                           transactions=txs,
                           total_entradas=total_entradas,
                           total_gastos=total_gastos,
                           total_investimentos=total_investimentos,
                           saldo=saldo,
                           chart_labels=chart_labels,
                           entradas_data=entradas_data,
                           gastos_data=gastos_data)
