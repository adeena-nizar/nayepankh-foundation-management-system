import os

SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
SQLALCHEMY_TRACK_MODIFICATIONS = False

from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Volunteer, Event, EventRegistration, ContactMessage, BlogPost, Donation
from config import Config
from functools import wraps

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'warning'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Decorator to secure admin pages
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please log in as an administrator first.', 'warning')
            return redirect(url_for('login'))
        if current_user.role != 'admin':
            flash('Access denied. Administrator privileges are required.', 'danger')
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated_function

# Shell command, route, or main interceptor to initialize database structure and seed data
def seed_database():
    db_path = os.path.join(app.config['BASE_DIR'], 'database', 'nayepankh.db')
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    db.create_all()
    
    # Check if we already have users
    if User.query.first() is not None:
        return
        
    print("Database is empty. Seeding initial NayePankh Foundation data...")
    
    # Create Default Admin
    admin_user = User(email='admin@nayepankh.com', full_name='Prashast Singh', role='admin')
    admin_user.set_password('admin123')
    db.session.add(admin_user)
    
    # Create Default Volunteer User
    vol_user = User(email='volunteer@nayepankh.com', full_name='Ananya Sharma', role='volunteer')
    vol_user.set_password('vol123')
    db.session.add(vol_user)
    
    db.session.commit()
    
    # Create Volunteer Profile
    vol_profile = Volunteer(
        user_id=vol_user.id,
        full_name='Ananya Sharma',
        email='volunteer@nayepankh.com',
        phone='+91 8318500748',
        city='Kanpur',
        skills='Primary School Teaching, Painting, English Speaking',
        availability='weekends',
        motivation='I believe education is the ultimate passport to the future and can give children real wings of hope.',
        status='approved'
    )
    db.session.add(vol_profile)
    
    # Create Pending Volunteer Seed
    pending_vol = Volunteer(
        full_name='Rahul Verma',
        email='rahul.verma@gmail.com',
        phone='+91 8877665544',
        city='Kanpur',
        skills='Social Media and Photography',
        availability='weekdays',
        motivation='Incredibly inspired by NayePankh hygiene campaigns. I want to assist in operations and food distribution drives.',
        status='pending'
    )
    db.session.add(pending_vol)
    
    # Seed Events
    e1 = Event(
        title='Wings of Hope: Educational Kit Distribution Drive',
        description='Join us in distributing study materials, registers, drawing boxes, and basic books to 300+ children in the street settlements and slums of Kanpur. Education is the greatest tool for growth, and we are giving these books to pupils who need them most.',
        date='2026-07-15',
        time='10:00 AM',
        location='P Road Slum Area, Kanpur',
        capacity=35,
        banner_image='https://picsum.photos/seed/education/800/450',
        registered_count=1
    )
    e2 = Event(
        title='Nari Shakti: Women Hygiene & Wellness Seminar',
        description='A comprehensive interactive workshop on menstrual health, sanitary safety, and personal wellness. We will assemble and deliver 500+ premium hygiene kits to women in underdeveloped areas of Kanpur, supported by leading community medical experts.',
        date='2026-08-01',
        time='11:00 AM',
        location='Community Hall, P Road, Kanpur',
        capacity=50,
        banner_image='https://picsum.photos/seed/hygiene/800/450',
        registered_count=0
    )
    db.session.add_all([e1, e2])
    db.session.commit()
    
    # Add Event Registration for u2 on e1
    reg = EventRegistration(
        event_id=e1.id,
        user_id=vol_user.id,
        full_name='Ananya Sharma',
        email='volunteer@nayepankh.com',
        status='registered'
    )
    db.session.add(reg)
    
    # Seed Contact Messages
    m1 = ContactMessage(
        name='Rajesh Kumar',
        email='rajeshk@gmail.com',
        subject='CSR Sponsorship Collaboration Inquiry',
        message='Hello NayePankh team, we are highly impressed by your community education activities in Kanpur. We would love to discuss a corporate sponsorship deal to support study bags for 1000 kids. Please share your availability.',
        status='unread'
    )
    m2 = ContactMessage(
        name='Siddharth Roy',
        email='sidroy@outlook.com',
        subject='Donation Certificate tax benefits',
        message='Could you please confirm if the donations processed through nayepankh.com website are eligible for 80G tax clearance certificates inside Uttar Pradesh state?',
        status='replied',
        reply_content='Yes! All donations on NayePankh are eligible for 80G tax-exemption receipts. The certificates are sent automated to your registered email.'
    )
    db.session.add_all([m1, m2])
    
    # Seed Blog Posts
    b1 = BlogPost(
        title='Transforming Slum Education: One child at a Time',
        excerpt='How volunteer teaching sessions under basic shelter spaces has bridged the primary educational gaps for 150+ underprivileged children.',
        content='Education is recognized globally as a fundamental human right, but remains a far-fetched dream for millions of underprivileged children in India. Our project, "Shiksha", attempts to bridge this gap. Every Sunday, our passionate volunteer group gathers under flyovers and community shelters to conduct classes in Mathematics, Elementary Science, and soft speaking skills. By offering basic learning materials and high-energy lessons, we have successfully enrolled more than 150 children into formal government education systems. The spark in their eyes upon realizing they can solve simple arithmetic is what keeps our entire NGO driven.',
        author='Prashast Singh',
        banner_image='https://picsum.photos/seed/slumedu/800/400',
        tags_string='Education, Slums, Volunteering',
        read_time='4 min read'
    )
    db.session.add(b1)
    
    # Seed Donations
    d1 = Donation(
        donor_name='Rohan Gupta',
        email='rohang@gmail.com',
        amount=5000.0,
        message='Grateful to support your incredible Shiksha mission. Keep giving wings!'
    )
    d2 = Donation(
        donor_name='Meera Desai',
        email='meera.desai@yahoo.com',
        amount=12500.0,
        message='For the sanitization kits distribution drive. Kudos to NayePankh Founders!'
    )
    db.session.add_all([d1, d2])
    
    db.session.commit()
    print("Seeding completed successfully.")


# ==============================================================================
# PUBLIC ROUTES
# ==============================================================================

@app.route('/')
def home():
    events = Event.query.order_by(Event.id.desc()).limit(3).all()
    blogs = BlogPost.query.order_by(BlogPost.id.desc()).limit(3).all()
    
    # Fetch aggregates for landing stats counter
    total_volunteers = Volunteer.query.filter_by(status='approved').count() + 140
    total_events = Event.query.count() + 18
    total_donations = db.session.query(db.func.sum(Donation.amount)).scalar() or 0
    total_messages = ContactMessage.query.count()
    
    return render_template(
        'index.html', 
        events=events, 
        blogs=blogs,
        stat_vol=total_volunteers,
        stat_events=total_events,
        stat_donations=total_donations
    )

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/programs')
def programs():
    return render_template('programs.html')

@app.route('/events')
def events():
    search_q = request.args.get('search', '')
    if search_q:
        events_list = Event.query.filter(
            (Event.title.ilike(f'%{search_q}%')) | 
            (Event.description.ilike(f'%{search_q}%')) |
            (Event.location.ilike(f'%{search_q}%'))
        ).all()
    else:
        events_list = Event.query.order_by(Event.id.desc()).all()
    return render_template('events.html', events=events_list, search_q=search_q)

@app.route('/events/<int:event_id>')
def event_details(event_id):
    event = Event.query.get_or_404(event_id)
    is_registered = False
    if current_user.is_authenticated:
        reg = EventRegistration.query.filter_by(event_id=event.id, user_id=current_user.id).first()
        is_registered = reg is not None
    return render_template('event_details.html', event=event, is_registered=is_registered)

@app.route('/volunteer/register', methods=['GET', 'POST'])
def volunteer_registration():
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        city = request.form.get('city')
        skills = request.form.get('skills')
        availability = request.form.get('availability', 'weekends')
        motivation = request.form.get('motivation')

        if not full_name or not email or not phone or not city:
            flash('Required configuration fields name, phone, email, and city are missing!', 'danger')
            return redirect(url_for('volunteer_registration'))

        # Check existing volunteer with this email
        ex_vol = Volunteer.query.filter_by(email=email).first()
        if ex_vol:
            # If it is a skeleton profile pre-seeded during auth signup, allow completing it
            if current_user.is_authenticated and ex_vol.user_id == current_user.id and (not ex_vol.phone or not ex_vol.city):
                ex_vol.full_name = full_name
                ex_vol.phone = phone
                ex_vol.city = city
                ex_vol.skills = skills or ex_vol.skills
                ex_vol.availability = availability or ex_vol.availability
                ex_vol.motivation = motivation or ex_vol.motivation
                ex_vol.created_at = datetime.utcnow()
                db.session.commit()
                flash('Your volunteer profile details have been successfully completed and submitted!', 'success')
                return redirect(url_for('volunteer_registration'))
            else:
                flash('A volunteer application has already been registered with this email address.', 'warning')
                return redirect(url_for('volunteer_registration'))

        # Check if we should link to an authenticated user
        usr_id = current_user.id if (current_user.is_authenticated and current_user.email == email) else None

        new_vol = Volunteer(
            user_id=usr_id,
            full_name=full_name,
            email=email,
            phone=phone,
            city=city,
            skills=skills,
            availability=availability,
            motivation=motivation,
            status='pending'
        )
        db.session.add(new_vol)
        db.session.commit()
        flash('Thank you! Your profile registration has been successfully filed with NayePankh Admin. We will reach back shortly.', 'success')
        return redirect(url_for('volunteer_registration'))
        
    return render_template('register_volunteer.html')

@app.route('/blog')
def blog():
    search_q = request.args.get('search', '')
    if search_q:
        posts = BlogPost.query.filter(
            (BlogPost.title.ilike(f'%{search_q}%')) | 
            (BlogPost.content.ilike(f'%{search_q}%'))
        ).all()
    else:
        posts = BlogPost.query.order_by(BlogPost.id.desc()).all()
    return render_template('blog.html', posts=posts, search_q=search_q)

@app.route('/blog/<int:post_id>')
def blog_details(post_id):
    post = BlogPost.query.get_or_404(post_id)
    recent_posts = BlogPost.query.filter(BlogPost.id != post_id).limit(3).all()
    return render_template('blog_details.html', post=post, recent_posts=recent_posts)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        if not name or not email or not subject or not message:
            flash('All configuration inputs are required to submit custom feedback.', 'danger')
            return redirect(url_for('contact'))

        new_msg = ContactMessage(name=name, email=email, subject=subject, message=message, status='unread')
        db.session.add(new_msg)
        db.session.commit()
        flash('Your message has been filed successfully. Our help desk team will review and reply within 24 hours.', 'success')
        return redirect(url_for('contact'))

    return render_template('contact.html')

@app.route('/donate', methods=['GET', 'POST'])
def donate():
    if request.method == 'POST':
        donor_name = request.form.get('donor_name')
        email = request.form.get('email')
        amount = request.form.get('amount')
        message = request.form.get('message', '')

        try:
            amt_float = float(amount)
            if amt_float <= 0:
                raise ValueError()
        except:
            flash('Please enter a valid, positive donation amount (INR).', 'danger')
            return redirect(url_for('donate'))

        if not donor_name or not email:
            flash('Donor credentials and email inputs are strictly mandatory.', 'danger')
            return redirect(url_for('donate'))

        new_donation = Donation(donor_name=donor_name, email=email, amount=amt_float, message=message)
        db.session.add(new_donation)
        db.session.commit()
        
        flash(f'Thank you {donor_name}! A secure automated payment simulation succeeded! Your contribution of ₹{amt_float:,.2f} is recorded.', 'success')
        return redirect(url_for('donate'))

    return render_template('donate.html')

# ==============================================================================
# AUTH FUNCTIONS
# ==============================================================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))

    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user)
            flash(f'Welcome back, {user.full_name}!', 'success')
            if user.role == 'admin':
                return redirect(url_for('admin_dashboard'))
            return redirect(url_for('home'))
        else:
            flash('Invalid email address or passcode credentials.', 'danger')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))

    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role', 'volunteer')

        if not full_name or not email or not password:
            flash('All requested input fields are compulsory.', 'danger')
            return redirect(url_for('register'))

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('This email address has already been registered.', 'warning')
            return redirect(url_for('register'))

        new_user = User(email=email, full_name=full_name, role=role)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        # Auto-create profile skeleton for volunteer registration flow
        if role == 'volunteer':
            new_vol = Volunteer(
                user_id=new_user.id,
                full_name=full_name,
                email=email,
                phone='',
                city='',
                skills='General Help',
                availability='weekends',
                motivation='Account created during general user checkout registration.',
                status='pending'
            )
            db.session.add(new_vol)
            db.session.commit()

        flash('Your login records are successfully registered. You can log in now!', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have logged out of NayePankh session.', 'info')
    return redirect(url_for('home'))

# ==============================================================================
# SECURED EVENT ACTIONS
# ==============================================================================

@app.route('/events/<int:event_id>/register-action', methods=['POST'])
@login_required
def register_for_event(event_id):
    event = Event.query.get_or_404(event_id)
    
    # Check if already registered
    existing_reg = EventRegistration.query.filter_by(event_id=event.id, user_id=current_user.id).first()
    if existing_reg:
        flash('You have already applied and registered for this campaign!', 'warning')
        return redirect(url_for('event_details', event_id=event.id))
        
    if event.registered_count >= event.capacity:
        flash('This campaign has reached its seating capacity limits.', 'danger')
        return redirect(url_for('event_details', event_id=event.id))
        
    new_reg = EventRegistration(
        event_id=event.id,
        user_id=current_user.id,
        full_name=current_user.full_name,
        email=current_user.email,
        status='registered'
    )
    event.registered_count += 1
    db.session.add(new_reg)
    db.session.commit()
    
    flash('Campaign seat registered! Thank you for standing up with NayePankh.', 'success')
    return redirect(url_for('event_details', event_id=event.id))


# ==============================================================================
# SECURED ADMIN CRUD WORKSPACE
# ==============================================================================

@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    total_users = User.query.count()
    total_vols = Volunteer.query.count()
    approved_vols = Volunteer.query.filter_by(status='approved').count()
    total_events = Event.query.count()
    total_regs = EventRegistration.query.count()
    total_msgs = ContactMessage.query.count()
    total_donations = db.session.query(db.func.sum(Donation.amount)).scalar() or 0.0
    
    recent_donations = Donation.query.order_by(Donation.id.desc()).limit(5).all()
    recent_vols = Volunteer.query.order_by(Volunteer.id.desc()).limit(5).all()
    recent_msgs = ContactMessage.query.order_by(ContactMessage.id.desc()).limit(5).all()
    
    return render_template(
        'admin/dashboard.html',
        total_users=total_users,
        total_vols=total_vols,
        approved_vols=approved_vols,
        total_events=total_events,
        total_regs=total_regs,
        total_msgs=total_msgs,
        total_donations=total_donations,
        recent_donations=recent_donations,
        recent_vols=recent_vols,
        recent_msgs=recent_msgs
    )

# 1. Manage Volunteers
@app.route('/admin/volunteers')
@admin_required
def admin_volunteers():
    search_q = request.args.get('search', '')
    status_filter = request.args.get('status', 'all')
    
    query = Volunteer.query
    if search_q:
        query = query.filter(
            (Volunteer.full_name.ilike(f'%{search_q}%')) | 
            (Volunteer.email.ilike(f'%{search_q}%')) |
            (Volunteer.city.ilike(f'%{search_q}%')) |
            (Volunteer.skills.ilike(f'%{search_q}%'))
        )
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
        
    vols = query.order_by(Volunteer.id.desc()).all()
    return render_template('admin/volunteers.html', volunteers=vols, search_q=search_q, status_filter=status_filter)

@app.route('/admin/volunteers/<int:vol_id>/status', methods=['POST'])
@admin_required
def update_volunteer_status(vol_id):
    vol = Volunteer.query.get_or_404(vol_id)
    new_status = request.form.get('status')
    if new_status in ['approved', 'rejected', 'pending']:
        vol.status = new_status
        db.session.commit()
        flash(f'Volunteer {vol.full_name} record has been updated to {new_status}.', 'success')
    return redirect(url_for('admin_volunteers'))

@app.route('/admin/volunteers/<int:vol_id>/edit', methods=['POST'])
@admin_required
def edit_volunteer(vol_id):
    vol = Volunteer.query.get_or_404(vol_id)
    vol.full_name = request.form.get('full_name', vol.full_name)
    vol.phone = request.form.get('phone', vol.phone)
    vol.city = request.form.get('city', vol.city)
    vol.skills = request.form.get('skills', vol.skills)
    vol.availability = request.form.get('availability', vol.availability)
    vol.motivation = request.form.get('motivation', vol.motivation)
    
    db.session.commit()
    flash(f'Volunteer details for {vol.full_name} updated.', 'success')
    return redirect(url_for('admin_volunteers'))

@app.route('/admin/volunteers/<int:vol_id>/delete', methods=['POST'])
@admin_required
def delete_volunteer(vol_id):
    vol = Volunteer.query.get_or_404(vol_id)
    name = vol.full_name
    db.session.delete(vol)
    db.session.commit()
    flash(f'Volunteer registration {name} has been removed.', 'info')
    return redirect(url_for('admin_volunteers'))

# 2. Manage Events
@app.route('/admin/events', methods=['GET', 'POST'])
@admin_required
def admin_events():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        date = request.form.get('date')
        time = request.form.get('time')
        location = request.form.get('location')
        capacity = int(request.form.get('capacity', 50))
        banner_image = request.form.get('banner_image') or 'https://picsum.photos/seed/event/800/450'

        new_ev = Event(
            title=title,
            description=description,
            date=date,
            time=time,
            location=location,
            capacity=capacity,
            banner_image=banner_image
        )
        db.session.add(new_ev)
        db.session.commit()
        flash('New campaign successfully posted for public registry!', 'success')
        return redirect(url_for('admin_events'))

    events_list = Event.query.order_by(Event.id.desc()).all()
    return render_template('admin/events.html', events=events_list)

@app.route('/admin/events/<int:event_id>/edit', methods=['POST'])
@admin_required
def edit_event(event_id):
    ev = Event.query.get_or_404(event_id)
    ev.title = request.form.get('title', ev.title)
    ev.description = request.form.get('description', ev.description)
    ev.date = request.form.get('date', ev.date)
    ev.time = request.form.get('time', ev.time)
    ev.location = request.form.get('location', ev.location)
    ev.capacity = int(request.form.get('capacity', ev.capacity))
    ev.banner_image = request.form.get('banner_image') or ev.banner_image
    
    db.session.commit()
    flash('Campaign metadata has been fully updated.', 'success')
    return redirect(url_for('admin_events'))

@app.route('/admin/events/<int:event_id>/delete', methods=['POST'])
@admin_required
def delete_event(event_id):
    ev = Event.query.get_or_404(event_id)
    db.session.delete(ev)
    db.session.commit()
    flash('NGO campaign registration destroyed from live registry.', 'info')
    return redirect(url_for('admin_events'))

# 3. Manage Blog
@app.route('/admin/blog', methods=['GET', 'POST'])
@admin_required
def admin_blog():
    if request.method == 'POST':
        title = request.form.get('title')
        excerpt = request.form.get('excerpt')
        content = request.form.get('content')
        author = request.form.get('author', 'Prashast Singh')
        banner_image = request.form.get('banner_image') or 'https://picsum.photos/seed/blog/800/400'
        tags_string = request.form.get('tags_string') or 'Education'
        read_time = request.form.get('read_time', '5 min read')

        new_post = BlogPost(
            title=title,
            excerpt=excerpt,
            content=content,
            author=author,
            banner_image=banner_image,
            tags_string=tags_string,
            read_time=read_time
        )
        db.session.add(new_post)
        db.session.commit()
        flash('Blog article successfully listed in editorial diaries!', 'success')
        return redirect(url_for('admin_blog'))

    posts = BlogPost.query.order_by(BlogPost.id.desc()).all()
    return render_template('admin/blog.html', posts=posts)

@app.route('/admin/blog/<int:post_id>/edit', methods=['POST'])
@admin_required
def edit_blog(post_id):
    post = BlogPost.query.get_or_404(post_id)
    post.title = request.form.get('title', post.title)
    post.excerpt = request.form.get('excerpt', post.excerpt)
    post.content = request.form.get('content', post.content)
    post.author = request.form.get('author', post.author)
    post.banner_image = request.form.get('banner_image') or post.banner_image
    post.tags_string = request.form.get('tags_string', post.tags_string)
    post.read_time = request.form.get('read_time', post.read_time)
    
    db.session.commit()
    flash('Blog editorial has been synchronized.', 'success')
    return redirect(url_for('admin_blog'))

@app.route('/admin/blog/<int:post_id>/delete', methods=['POST'])
@admin_required
def delete_blog(post_id):
    post = BlogPost.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('Editorial dispatch deleted success.', 'info')
    return redirect(url_for('admin_blog'))

# 4. Manage Contact Messages
@app.route('/admin/messages')
@admin_required
def admin_messages():
    msgs = ContactMessage.query.order_by(ContactMessage.id.desc()).all()
    return render_template('admin/messages.html', messages=msgs)

@app.route('/admin/messages/<int:msg_id>/reply', methods=['POST'])
@admin_required
def reply_message(msg_id):
    msg = ContactMessage.query.get_or_404(msg_id)
    reply_content = request.form.get('reply_content')
    if reply_content:
        msg.status = 'replied'
        msg.reply_content = reply_content
        db.session.commit()
        flash(f'Reply log for message {msg.id} filed successfully.', 'success')
    return redirect(url_for('admin_messages'))

@app.route('/admin/messages/<int:msg_id>/delete', methods=['POST'])
@admin_required
def delete_message(msg_id):
    msg = ContactMessage.query.get_or_404(msg_id)
    db.session.delete(msg)
    db.session.commit()
    flash('Visitor ticket query removed from active listings.', 'info')
    return redirect(url_for('admin_messages'))

# 5. Manage Donations
@app.route('/admin/donations', methods=['GET', 'POST'])
@admin_required
def admin_donations():
    if request.method == 'POST':
        donor_name = request.form.get('donor_name')
        email = request.form.get('email')
        amount = float(request.form.get('amount', 0))
        message = request.form.get('message', '')

        if amount > 0 and donor_name and email:
            new_donation = Donation(donor_name=donor_name, email=email, amount=amount, message=message)
            db.session.add(new_donation)
            db.session.commit()
            flash('Manual offline donation logs applied completely.', 'success')
            return redirect(url_for('admin_donations'))

    donations_list = Donation.query.order_by(Donation.id.desc()).all()
    total_donations_collected = db.session.query(db.func.sum(Donation.amount)).scalar() or 0.0
    return render_template('admin/donations.html', donations=donations_list, total_collected=total_donations_collected)


# ==============================================================================
# MAIN INITIALIZER
# ==============================================================================

if __name__ == '__main__':
    with app.app_context():
        seed_database()
        
    # Bind to 0.0.0.0 and Port 5000 (standard Flask development port or custom environment variables)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
