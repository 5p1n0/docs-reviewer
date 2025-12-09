from app import create_app, db
from models import User, Course, Content, Video, Attachment, AssignedCourse, Consumption, CourseConsumption
from datetime import datetime, timedelta

def seed_database():
    """Populate database with sample data."""
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        print("🌱 Starting database seeding...")
        
        # Create users - Corporate environment
        users = [
            # Employees
            User(name="Sarah Anderson", email="sarah.anderson@company.com", role="employee"),
            User(name="Michael Chen", email="michael.chen@company.com", role="employee"),
            User(name="Jennifer Martinez", email="jennifer.martinez@company.com", role="employee"),
            User(name="David Wilson", email="david.wilson@company.com", role="employee"),
            User(name="Emma Johnson", email="emma.johnson@company.com", role="employee"),
            
            # Department Managers
            User(name="Robert Thompson", email="robert.thompson@company.com", role="manager"),
            User(name="Lisa Garcia", email="lisa.garcia@company.com", role="manager"),
            
            # Training & Development Team
            User(name="James Patterson", email="james.patterson@company.com", role="instructor"),
            User(name="Michelle Brown", email="michelle.brown@company.com", role="instructor"),
            
            # HR & Admin
            User(name="Richard Davis", email="richard.davis@company.com", role="admin"),
        ]
        
        for user in users:
            db.session.add(user)
        db.session.commit()
        print(f"✓ Created {len(users)} users")
        
        # Create courses - Corporate training
        courses = [
            Course(
                title="Compliance and Data Security",
                description="Annual compliance training covering GDPR, data protection, and security protocols",
                created_at=datetime.utcnow() - timedelta(days=30),
                updated_at=datetime.utcnow() - timedelta(days=30)
            ),
            Course(
                title="Leadership Development",
                description="Essential skills for managers and team leads in our organization",
                created_at=datetime.utcnow() - timedelta(days=20),
                updated_at=datetime.utcnow() - timedelta(days=20)
            ),
            Course(
                title="Workplace Diversity and Inclusion",
                description="Understanding diversity, equity, and inclusion in the workplace",
                created_at=datetime.utcnow() - timedelta(days=15),
                updated_at=datetime.utcnow() - timedelta(days=15)
            ),
            Course(
                title="Product Knowledge Certification",
                description="Deep dive into company products and services for sales and support teams",
                created_at=datetime.utcnow() - timedelta(days=10),
                updated_at=datetime.utcnow() - timedelta(days=10)
            ),
            Course(
                title="Communication and Collaboration",
                description="Effective communication strategies and teamwork techniques",
                created_at=datetime.utcnow() - timedelta(days=5),
                updated_at=datetime.utcnow() - timedelta(days=5)
            ),
        ]
        
        for course in courses:
            db.session.add(course)
        db.session.commit()
        print(f"✓ Created {len(courses)} courses")
        
        # Create content for each course
        contents = []
        content_data = [
            {"course": courses[0], "title": "GDPR Fundamentals", "type": "video"},
            {"course": courses[0], "title": "Data Classification", "type": "video"},
            {"course": courses[0], "title": "Security Best Practices", "type": "document"},
            {"course": courses[0], "title": "Incident Reporting", "type": "document"},
            {"course": courses[1], "title": "Delegation Strategies", "type": "video"},
            {"course": courses[1], "title": "Performance Management", "type": "video"},
            {"course": courses[1], "title": "Team Building", "type": "document"},
            {"course": courses[2], "title": "Diversity Awareness", "type": "video"},
            {"course": courses[2], "title": "Inclusive Communication", "type": "document"},
            {"course": courses[3], "title": "Product Overview", "type": "video"},
            {"course": courses[3], "title": "Feature Deep Dive", "type": "video"},
            {"course": courses[3], "title": "Competitive Analysis", "type": "document"},
            {"course": courses[4], "title": "Active Listening", "type": "video"},
            {"course": courses[4], "title": "Written Communication", "type": "document"},
        ]
        
        for data in content_data:
            content = Content(
                course_id=data["course"].course_id,
                title=data["title"],
                type=data["type"]
            )
            contents.append(content)
            db.session.add(content)
        db.session.commit()
        print(f"✓ Created {len(contents)} content items")
        
        # Create assigned courses - All employees get compliance training
        assigned_courses = []
        
        # Compliance training for all employees
        for user in users[:7]:  # All employees and managers
            assigned_course = AssignedCourse(
                user_id=user.user_id,
                course_id=courses[0].course_id,  # Compliance
                visible=True
            )
            assigned_courses.append(assigned_course)
            db.session.add(assigned_course)
        
        # Leadership training for managers
        for user in users[5:7]:  # Managers
            assigned_course = AssignedCourse(
                user_id=user.user_id,
                course_id=courses[1].course_id,  # Leadership
                visible=True
            )
            assigned_courses.append(assigned_course)
            db.session.add(assigned_course)
        
        # Diversity training for all
        for user in users[:9]:  # All except admin
            assigned_course = AssignedCourse(
                user_id=user.user_id,
                course_id=courses[2].course_id,  # Diversity
                visible=True
            )
            assigned_courses.append(assigned_course)
            db.session.add(assigned_course)
        
        # Product knowledge for employees
        for user in users[:5]:  # Employees
            assigned_course = AssignedCourse(
                user_id=user.user_id,
                course_id=courses[3].course_id,  # Product
                visible=True
            )
            assigned_courses.append(assigned_course)
            db.session.add(assigned_course)
        
        # Communication training for all
        for user in users[:9]:  # All except admin
            assigned_course = AssignedCourse(
                user_id=user.user_id,
                course_id=courses[4].course_id,  # Communication
                visible=True
            )
            assigned_courses.append(assigned_course)
            db.session.add(assigned_course)
        
        db.session.commit()
        print(f"✓ Created {len(assigned_courses)} assigned courses")
        
        # Create consumption records
        consumptions = []
        for assigned_course in assigned_courses:
            course = assigned_course.course
            for content in course.contents[:2]:  # First 2 contents per course
                consumption = Consumption(
                    user_id=assigned_course.user_id,
                    content_id=content.content_id,
                    start_ts=datetime.utcnow() - timedelta(days=5),
                    last_seen_ts=datetime.utcnow() - timedelta(days=1),
                    completed_ts=datetime.utcnow() if content.type == "document" else None,
                    progress_percent=100.0 if content.type == "document" else 65.0
                )
                consumptions.append(consumption)
                db.session.add(consumption)
        db.session.commit()
        print(f"✓ Created {len(consumptions)} consumption records")
        
        # Create course consumption records
        course_consumptions = []
        for assigned_course in assigned_courses:
            course_consumption = CourseConsumption(
                user_id=assigned_course.user_id,
                assigned_course_id=assigned_course.assigned_course_id,
                start_ts=datetime.utcnow() - timedelta(days=5),
                completed_ts=None,
                progress_percent=45.0
            )
            course_consumptions.append(course_consumption)
            db.session.add(course_consumption)
        db.session.commit()
        print(f"✓ Created {len(course_consumptions)} course consumption records")
        
        print("\n✨ Database seeding completed successfully!")
        print("\nSummary:")
        print(f"  • Users: {User.query.count()}")
        print(f"  • Courses: {Course.query.count()}")
        print(f"  • Content: {Content.query.count()}")
        print(f"  • Assigned Courses: {AssignedCourse.query.count()}")
        print(f"  • Consumptions: {Consumption.query.count()}")
        print(f"  • Course Consumptions: {CourseConsumption.query.count()}")

if __name__ == '__main__':
    seed_database()
