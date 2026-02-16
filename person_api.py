from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# MySQL Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:password@localhost:3306/genai'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Person Model
class Person(db.Model):
    __tablename__ = 'person'
    
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    
    def to_dict(self):
        return {
            'sno': self.sno,
            'name': self.name,
            'city': self.city
        }


# Root endpoint
@app.route('/', methods=['GET'])
def read_root():
    """Root endpoint"""
    return jsonify({
        "message": "Welcome to Person Management API",
        "endpoints": {
            "GET /persons": "Retrieve all persons",
            "GET /persons/<sno>": "Retrieve a person by serial number",
            "POST /persons": "Create a new person",
            "PUT /persons/<sno>": "Update a person",
            "DELETE /persons/<sno>": "Delete a person"
        }
    }), 200


# Get all persons
@app.route('/persons', methods=['GET'])
def get_all_persons():
    """Retrieve all persons from the database"""
    try:
        persons = Person.query.all()
        return jsonify({
            'success': True,
            'count': len(persons),
            'data': [person.to_dict() for person in persons]
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# Get a person by serial number
@app.route('/persons/<int:sno>', methods=['GET'])
def get_person(sno):
    """Retrieve a specific person by serial number"""
    try:
        person = Person.query.get(sno)
        if not person:
            return jsonify({
                'success': False,
                'error': f'Person with sno {sno} not found'
            }), 404
        
        return jsonify({
            'success': True,
            'data': person.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


        # Create a new person
@app.route('/persons', methods=['POST'])
def create_person():
            """Create a new person in the database"""
            try:
                data = request.get_json() # request body should be JSON with 'sno', 'name' and 'city' fields
                
                # Validate required fields
                if not data or 'sno' not in data or 'name' not in data or 'city' not in data:
                    return jsonify({
                        'success': False,
                        'error': 'Missing required fields. Please provide sno, name and city.'
                    }), 400
                
                # Create new person
                new_person = Person(
                    sno=data['sno'],
                    name=data['name'],
                    city=data['city']
                )
                
                db.session.add(new_person)
                db.session.commit()
                
                return jsonify({
                    'success': True,
                    'message': 'Person created successfully',
                    'data': new_person.to_dict()
                }), 201
            except Exception as e:
                db.session.rollback()
                return jsonify({
                    'success': False,
                    'error': str(e)
                }), 500


        # Update a person
@app.route('/persons/<int:sno>', methods=['PUT'])
def update_person(sno):
            """Update an existing person"""
            try:
                person = Person.query.get(sno)
                if not person:
                    return jsonify({
                        'success': False,
                        'error': f'Person with sno {sno} not found'
                    }), 404
                
                data = request.get_json()
                
                # Update fields if provided
                if 'name' in data:
                    person.name = data['name']
                if 'city' in data:
                    person.city = data['city']
                
                db.session.commit()
                
                return jsonify({
                    'success': True,
                    'message': 'Person updated successfully',
                    'data': person.to_dict()
                }), 200
            except Exception as e:
                db.session.rollback()
                return jsonify({
                    'success': False,
                    'error': str(e)
                }), 500


# Delete a person
@app.route('/persons/<int:sno>', methods=['DELETE'])
def delete_person(sno):
    """Delete a person from the database"""
    try:
        person = Person.query.get(sno)
        if not person:
            return jsonify({
                'success': False,
                'error': f'Person with sno {sno} not found'
            }), 404
        
        db.session.delete(person)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Person with sno {sno} deleted successfully'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    # Create database tables if they don't exist
    with app.app_context():
        db.create_all()
    
    # Run the Flask development server on port 5000
    app.run(debug=True, host='0.0.0.0', port=5000)
