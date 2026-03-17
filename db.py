import enum

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_db(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()

class User(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(80), nullable=False)
    mobileNumber=db.Column(db.String(20), unique=True, nullable=False)
    email=db.Column(db.String(120), unique=True, nullable=False)
    status=db.Column(db.String(20), nullable=False)
    deleteStatus=db.Column(db.String(20), nullable=False)
    create_at=db.Column(db.DateTime, nullable=False)
    update_at=db.Column(db.DateTime,onupdate=db.func.current_timestamp(), nullable=False)
    delete_at=db.Column(db.DateTime, nullable=True)
    remarks=db.Column(db.List, nullable=True)


class Vendor(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    businessName=db.Column(db.String(80), nullable=False)
    userId=db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    businessType=db.Column(db.String(80), nullable=False)
    tradeName=db.Column(db.String(80), nullable=False)
    status=db.Column(db.String(20), nullable=False)
    verified_by=db.Column(db.String(80), nullable=True)
    remarks=db.Column(db.List, nullable=True)
    deleteStatus=db.Column(db.String(20), nullable=False)
    create_at=db.Column(db.DateTime, nullable=False)
    update_at=db.Column(db.DateTime,onupdate=db.func.current_timestamp(), nullable=False)
    delete_at=db.Column(db.DateTime, nullable=True)

class Files:
    id=db.Column(db.Integer, primary_key=True)
    entityName=enum('User', 'Vendor', 'Product', 'Order', name='entity_name')
    entityId=db.Column(db.Integer, nullable=False)
    fileName=db.Column(db.String(255), nullable=False)  
    fileTitle=db.Column(db.String(255), nullable=False)
    filepath=db.Column(db.String(255), nullable=False)
    fileurl=db.Column(db.String(255), nullable=False)
    status=db.Column(db.String(20), nullable=False)
    verified_by=db.Column(db.String(80), nullable=True)
    verified_at=db.Column(db.DateTime, nullable=True)
    remarks=db.Column(db.List, nullable=True)
    create_at=db.Column(db.DateTime, nullable=False)
    update_at=db.Column(db.DateTime,onupdate=db.func.current_timestamp(), nullable=False)    
    delete_at=db.Column(db.DateTime, nullable=True)

class Wallet(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    userId=db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    WalletBalance=db.Column(db.Float, nullable=False)
    status=db.Column(db.String(20), nullable=False)
    remarks=db.Column(db.List, nullable=True)
    create_at=db.Column(db.DateTime, nullable=False)   
    update_at=db.Column(db.DateTime,onupdate=db.func.current_timestamp(), nullable=False)
    delete_at=db.Column(db.DateTime, nullable=True)


class walletTransaction(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    walletId=db.Column(db.Integer, db.ForeignKey('wallet.id'), nullable=False)
    transactionType=enum('Credit', 'Debit', name='transaction_type')
    amount=db.Column(db.Float, nullable=False)
    status=db.Column(db.String(20), nullable=False)
    remarks=db.Column(db.List, nullable=True)
    create_at=db.Column(db.DateTime, nullable=False)   
    update_at=db.Column(db.DateTime, onupdate=db.func.current_timestamp(), nullable=False)
    delete_at=db.Column(db.DateTime, nullable=True)

class OrderDetails(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    userId=db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    source_address=db.Column(db.String(255), nullable=False)
    destination_address=db.Column(db.String(255), nullable=False)
    courierPartnerId=db.Column(db.Integer, nullable=False)
    trackUrl=db.column(db.String(255),nullable=False)
    charges=db.Column(db.Float, nullable=False)
    deliveryStatus=db.Column(db.String(20), nullable=False)
    awb=db.Column(db.String(255), nullable=False)
    remarks=db.Column(db.List, nullable=True) 

class address(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    userId=db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    addressLine1=db.Column(db.String(255), nullable=False)
    addressLine2=db.Column(db.String(255), nullable=True)
    addressLine3=db.Column(db.String(255), nullable=True)
    landmark=db.Column(db.String(255), nullable=True)
    latlong=db.Column(db.String(255), nullable=True)
    googleMapUrl=db.Column(db.String(255), nullable=True)
    status=db.Column(db.String(20), nullable=False)
    deleteStatus=db.Column(db.String(20), nullable=False)
    primaryPersonName=db.Column(db.String(255), nullable=False)
    primaryPersonMobile=db.Column(db.String(20), nullable=False)
    secondaryPersonName=db.Column(db.String(255), nullable=True)
    secondaryPersonMobile=db.Column(db.String(20), nullable=True)
    remarks=db.Column(db.List, nullable=True)
    create_at=db.Column(db.DateTime, nullable=False)    
    update_at=db.Column(db.DateTime, onupdate=db.func.current_timestamp(), nullable=False)
    delete_at=db.Column(db.DateTime, nullable=True)

class CourierPartner(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(255), nullable=False)
    apiUrl=db.Column(db.String(255), nullable=False)
    apiKey=db.Column(db.String(255), nullable=False)
    paymentType=db.Column(db.String(255), nullable=False)
    balance=db.Column(db.Float, nullable=False)
    courierType=db.Column(db.String(255), nullable=False)
    remarks=db.Column(db.List, nullable=True)
    create_at=db.Column(db.DateTime, nullable=False)
    update_at=db.Column(db.DateTime, onupdate=db.func.current_timestamp(), nullable=False)
    delete_at=db.Column(db.DateTime, nullable=True)
    