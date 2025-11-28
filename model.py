import random

def is_valid_timetable(timetable, staff_schedule):
    """Check if there are no staff conflicts in the generated timetable."""
    for day, periods in timetable.items():
        assigned_staff = set()
        for period, session in periods.items():
            if session:
                subject, staff = session
                if staff in assigned_staff:
                    return False  # Conflict detected
                assigned_staff.add(staff)
    return True

def generate_timetable_with_accuracy(classes, lab_sessions):
    """Generate a conflict-free timetable using CSP with backtracking."""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    periods_per_day = 7
    timetable = {class_name: {day: {period: None for period in range(periods_per_day)} for day in days} for class_name in classes}
    
    staff_schedule = {staff: {day: [None] * periods_per_day for day in days} for class_name in classes for subject in classes[class_name] for staff in [classes[class_name][subject]['staff_name']]}
    
    def assign_subjects(class_name, day, period):
        if day == len(days):
            return True  # Timetable successfully filled
        
        next_day, next_period = (day, period + 1) if period + 1 < periods_per_day else (day + 1, 0)
        
        for subject, details in classes[class_name].items():
            staff = details['staff_name']
            if details['repetitions'] > 0 and not staff_schedule[staff][days[day]][period]:
                timetable[class_name][days[day]][period] = (subject, staff)
                staff_schedule[staff][days[day]][period] = class_name
                details['repetitions'] -= 1
                
                if assign_subjects(class_name, next_day, next_period):
                    return True
                
                # Backtrack
                timetable[class_name][days[day]][period] = None
                staff_schedule[staff][days[day]][period] = None
                details['repetitions'] += 1
        
        return assign_subjects(class_name, next_day, next_period)
    
    for class_name in classes:
        if not assign_subjects(class_name, 0, 0):
            return None  # Conflict detected, no valid timetable found
    
    return timetable