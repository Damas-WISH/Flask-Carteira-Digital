from flask import Blueprint, render_template, redirect, url_for, flash, request
from forms import TransactionForm
from extensions import db
from models import Transaction
from flask_login import login_required, current_user

tx_bp = Blueprint('transactions', __name__, template_folder='../templates', url_prefix='/transactions')

@tx_bp.route('/')
@login_required
def list_transactions():
    txs = Transaction.query.filter_by(user_id=current_user.id).order_by(Transaction.date.desc()).all()
    return render_template('transactions.html', transactions=txs)

@tx_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_transaction():
    form = TransactionForm()
    if form.validate_on_submit():
        date = form.date.data
        tx = Transaction(
            title=form.title.data,
            amount=form.amount.data,
            type=form.type.data,
            category=form.category.data or None,
            date=date if date else None,
            user_id=current_user.id
        )
        db.session.add(tx)
        db.session.commit()
        flash('Movimentação adicionada.', 'success')
        return redirect(url_for('transactions.list_transactions'))
    return render_template('transaction_form.html', form=form, action='Adicionar')

@tx_bp.route('/edit/<int:tx_id>', methods=['GET', 'POST'])
@login_required
def edit_transaction(tx_id):
    tx = Transaction.query.get_or_404(tx_id)
    if tx.user_id != current_user.id:
        flash('Acesso negado.', 'danger')
        return redirect(url_for('transactions.list_transactions'))
    form = TransactionForm(obj=tx)
    if form.validate_on_submit():
        tx.title = form.title.data
        tx.amount = form.amount.data
        tx.type = form.type.data
        tx.category = form.category.data or None
        tx.date = form.date.data or tx.date
        db.session.commit()
        flash('Movimentação atualizada.', 'success')
        return redirect(url_for('transactions.list_transactions'))
    return render_template('transaction_form.html', form=form, action='Editar')

@tx_bp.route('/delete/<int:tx_id>', methods=['POST'])
@login_required
def delete_transaction(tx_id):
    tx = Transaction.query.get_or_404(tx_id)
    if tx.user_id != current_user.id:
        flash('Acesso negado.', 'danger')
        return redirect(url_for('transactions.list_transactions'))
    db.session.delete(tx)
    db.session.commit()
    flash('Movimentação removida.', 'info')
    return redirect(url_for('transactions.list_transactions'))
