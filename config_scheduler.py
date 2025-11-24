#!/usr/bin/env python3
"""
Config-based Student Station Scheduler

This program uses the config.py file to load student names and other settings.
"""

try:
    from config import STUDENT_NAMES, STATIONS, NUM_WEEKS, DEFAULT_CSV_FILENAME
    config_available = True
except ImportError:
    config_available = False

from student_scheduler import StudentScheduler


def main():
    """Main function using configuration file."""
    print("Config-based Student Station Scheduler")
    print("=" * 50)
    
    scheduler = StudentScheduler()
    
    if config_available:
        # Use configuration from config.py
        if len(STUDENT_NAMES) != scheduler.num_students:
            print(f"Warning: Config has {len(STUDENT_NAMES)} names, but need {scheduler.num_students}")
            print("Using first 16 names or padding with defaults...")
            
        # Update scheduler with config values
        if len(STUDENT_NAMES) >= scheduler.num_students:
            scheduler.students = STUDENT_NAMES[:scheduler.num_students]
        else:
            # Pad with default names if not enough provided
            scheduler.students = STUDENT_NAMES[:]
            for i in range(len(STUDENT_NAMES), scheduler.num_students):
                scheduler.students.append(f"Student_{i+1:02d}")
        
        scheduler.stations = STATIONS
        scheduler.num_weeks = NUM_WEEKS
        
        print(f"Loaded configuration:")
        print(f"  - {len(scheduler.students)} students")
        print(f"  - {len(scheduler.stations)} stations")
        print(f"  - {scheduler.num_weeks} weeks")
        print(f"  - Student names from config.py")
    else:
        print("No config.py found, using default settings")
    
    print("\nGenerating schedule...")
    if scheduler.generate_fair_schedule():
        print("✅ Valid schedule generated!")
        
        # Show results
        scheduler.print_schedule()
        scheduler.print_student_summary()
        
        # Save to CSV
        filename = DEFAULT_CSV_FILENAME if config_available else "student_schedule.csv"
        scheduler.save_to_csv(filename)
        
        print("\n" + "="*80)
        print("SCHEDULE VALIDATION COMPLETE")
        print("✅ All constraints satisfied")
        
    else:
        print("❌ Failed to generate a valid schedule")


if __name__ == "__main__":
    main()
