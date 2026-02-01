from flask import Flask, render_template,request,jsonify
from sqlalchemy import Integer, String, DateTime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pyflush.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(app, model_class=Base)


class SuccessEntry(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    content: Mapped[str] = mapped_column(String, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/save_entry', methods=['POST'])
def save_entry():
    data = request.get_json()
    content = data.get('content')
    if content:
        entry = SuccessEntry(content=content)
        db.session.add(entry)
        db.session.commit()
        return jsonify({'status': 'success'}), 201
    return jsonify({'status': 'error', 'message': 'No content'}), 400

if __name__ == '__main__':
    app.run(debug=True)
