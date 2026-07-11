from datetime import datetime, date
from . import db
from werkzeug.security import generate_password_hash, check_password_hash

# Association tables for many-to-many if needed later
# Not needed for now based on schema

class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # admin, teacher, accountant, principal
    phone = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    # Student/Staff linked via one-to-one
    student = db.relationship('Student', backref='user', uselist=False)
    staff = db.relationship('Staff', backref='user', uselist=False)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.name}>'

class Class(db.Model):
    __tablename__ = 'class'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(10), nullable=False)  # LKG, UKG, 1st, etc.
    section = db.Column(db.String(5), default='A')
    academic_year = db.Column(db.String(9), nullable=False)  # e.g., '2024-2025'
    # Relationships
    students = db.relationship('Student', backref='class_ref', lazy=True)
    schedules = db.relationship('Schedule', backref='class_ref', lazy=True)
    fee_structures = db.relationship('FeeStructure', backref='class_ref', lazy=True)
    exams = db.relationship('Exam', backref='class_ref', lazy=True)
    
    __table_args__ = (db.UniqueConstraint('name', 'section', 'academic_year', name='_class_section_year_uc'),)
    
    def __repr__(self):
        return f'<Class {self.name}-{self.section} {self.academic_year}>'

class Student(db.Model):
    __tablename__ = 'student'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'), nullable=False)
    roll_no = db.Column(db.String(20), unique=True, nullable=False)
    parent_phone = db.Column(db.String(20), nullable=False)
    dob = db.Column(db.Date, nullable=False)
    # Relation to user for login (if student can login? Not in roles, but maybe parent portal later)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True)
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    attendances = db.relationship('StudentAttendance', backref='student', lazy=True, cascade='all, delete-orphan')
    leaves = db.relationship('StudentLeave', backref='student', lazy=True, cascade='all, delete-orphan')
    fee_payments = db.relationship('FeePayment', backref='student', lazy=True)
    marks = db.relationship('Mark', backref='student', lazy=True)
    yearly_results = db.relationship('YearlyResult', backref='student', lazy=True)
    
    def __repr__(self):
        return f'<Student {self.name} ({self.roll_no})>'

class Staff(db.Model):
    __tablename__ = 'staff'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(50), nullable=True)  # For teachers
    phone = db.Column(db.String(20), unique=True, nullable=False)
    designation = db.Column(db.String(50), nullable=True)  # Teacher, Clerk, etc.
    # Relation to user
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    attendances = db.relationship('StaffAttendance', foreign_keys='StaffAttendance.staff_id', backref='staff', lazy=True, cascade='all, delete-orphan')
    leaves = db.relationship('StaffLeave', foreign_keys='StaffLeave.staff_id', backref='staff', lazy=True, cascade='all, delete-orphan')
    schedules = db.relationship('Schedule', backref='staff', lazy=True)
    
    def __repr__(self):
        return f'<Staff {self.name}>'

class StudentAttendance(db.Model):
    __tablename__ = 'student_attendance'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(10), nullable=False)  # present, absent, on_leave
    marked_by = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)  # which staff marked
    marked_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('student_id', 'date', name='_student_date_uc'),)
    
    def __repr__(self):
        return f'<StudentAttendance {self.student_id} {self.date} {self.status}>'

class StudentLeave(db.Model):
    __tablename__ = 'student_leave'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    from_date = db.Column(db.Date, nullable=False)
    to_date = db.Column(db.Date, nullable=False)
    reason = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected
    applied_on = db.Column(db.DateTime, default=datetime.utcnow)
    approved_by = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)
    approved_at = db.Column(db.DateTime, nullable=True)
    
    def __repr__(self):
        return f'<StudentLeave {self.student_id} {self.from_date} to {self.to_date}>'

class StaffAttendance(db.Model):
    __tablename__ = 'staff_attendance'
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(10), nullable=False)  # present, absent, on_leave
    marked_by = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)  # could be self or admin
    marked_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('staff_id', 'date', name='_staff_date_uc'),)
    
    def __repr__(self):
        return f'<StaffAttendance {self.staff_id} {self.date} {self.status}>'

class StaffLeave(db.Model):
    __tablename__ = 'staff_leave'
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    from_date = db.Column(db.Date, nullable=False)
    to_date = db.Column(db.Date, nullable=False)
    reason = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), default='pending')
    applied_on = db.Column(db.DateTime, default=datetime.utcnow)
    approved_by = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)
    approved_at = db.Column(db.DateTime, nullable=True)
    
    def __repr__(self):
        return f'<StaffLeave {self.staff_id} {self.from_date} to {self.to_date}>'

class Schedule(db.Model):
    __tablename__ = 'schedule'
    id = db.Column(db.Integer, primary_key=True)
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    weekday = db.Column(db.Integer, nullable=False)  # 0=Monday, 6=Sunday
    period = db.Column(db.Integer, nullable=False)  # 1,2,3,... 
    subject = db.Column(db.String(50), nullable=False)
    
    __table_args__ = (db.UniqueConstraint('class_id', 'weekday', 'period', name='_class_weekday_period_uc'),)
    
    def __repr__(self):
        return f'<Schedule {self.class_id} {self.weekday}.{self.period} {self.subject}>'

class FeeStructure(db.Model):
    __tablename__ = 'fee_structure'
    id = db.Column(db.Integer, primary_key=True)
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'), nullable=False)
    academic_year = db.Column(db.String(9), nullable=False)
    annual_fee = db.Column(db.Integer, nullable=False)  # in currency units
    
    __table_args__ = (db.UniqueConstraint('class_id', 'academic_year', name='_class_year_uc'),)
    
    def __repr__(self):
        return f'<FeeSchedule {self.class_id} {self.academic_year}: {self.annual_fee}>'

class FeePayment(db.Model):
    __tablename__ = 'fee_payment'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    amount_paid = db.Column(db.Integer, nullable=False)
    paid_on = db.Column(db.Date, nullable=False)
    term = db.Column(db.String(20), nullable=False)  # e.g., 'Term1', 'Term2', 'Annual'
    balance = db.Column(db.Integer, nullable=False)  # remaining due after this payment
    receipt_no = db.Column(db.String(50), unique=True)
    collected_by = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)
    
    def __repr__(self):
        return f'<FeePayment {self.student_id} {self.amount_paid} on {self.paid_on}>'

class Exam(db.Model):
    __tablename__ = 'exam'
    id = db.Column(db.Integer, primary_key=True)
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'), nullable=False)
    name = db.Column(db.String(50), nullable=False)  # e.g., 'Midterm', 'Final'
    academic_year = db.Column(db.String(9), nullable=False)
    exam_date = db.Column(db.Date, nullable=False)
    
    marks = db.relationship('Mark', backref='exam', lazy=True)
    
    def __repr__(self):
        return f'<Exam {self.name} {self.academic_year} on {self.exam_date}>'

class Mark(db.Model):
    __tablename__ = 'mark'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    exam_id = db.Column(db.Integer, db.ForeignKey('exam.id'), nullable=False)
    subject = db.Column(db.String(50), nullable=False)
    marks_obtained = db.Column(db.Integer, nullable=False)
    max_matches = db.Column(db.Integer, nullable=False)
    
    __table_args__ = (db.UniqueConstraint('student_id', 'exam_id', 'subject', name='_student_exam_subject_uc'),)
    
    def __repr__(self):
        return f'<Mark {self.student_id} {self.exam_id} {self.subject}: {self.marks_obtained}/{self.max_marks}>'

class YearlyResult(db.Model):
    __tablename__ = 'yearly_result'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'), nullable=False)
    academic_year = db.Column(db.String(9), nullable=False)
    total_marks = db.Column(db.Integer, nullable=False)
    percentage = db.Column(db.Float, nullable=False)
    grade = db.Column(db.String(5), nullable=True)  # A, B, C, etc.
    result = db.Column(db.String(20), nullable=False)  # pass/fail
    promoted_to = db.Column(db.String(10), nullable=True)  # next class
    
    __table_args__ = (db.UniqueConstraint('student_id', 'academic_year', name='_student_year_uc'),)
    
    def __repr__(self):
        return f'<YearlyResult {self.student_id} {self.academic_year}: {self.percentage}% {self.result}>'

class NotificationLog(db.Model):
    __tablename__ = 'notification_log'
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(50), nullable=False)  # daily_report, exam_result, etc.
    message = db.Column(db.Text, nullable=False)
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), nullable=False)  # sent, failed, pending
    recipient = db.Column(db.String(20), nullable=False)  # phone number
    
    def __repr__(self):
        return f'<NotificationLog {self.type} to {self.recipient} at {self.sent_at}>'