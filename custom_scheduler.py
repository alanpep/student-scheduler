#!/usr/bin/env python3
"""
Customizable Student Station Scheduler

This program creates a schedule for students across stations over multiple weeks.
You can customize student names and other parameters.
"""

from student_scheduler import StudentScheduler


def main():
    """Main function with customizable options."""
    print("Customizable Student Station Scheduler")
    print("=" * 50)
    
    # Option to use custom student names
    use_custom_names = input("Do you want to enter custom student names? (y/n): ").lower().strip() == 'y'
    
    scheduler = StudentScheduler()
    
    if use_custom_names:
        print(f"\nPlease enter {scheduler.num_students} student names:")
        custom_names = []
        for i in range(scheduler.num_students):
            name = input(f"Student {i+1}: ").strip()
            if not name:
                name = f"Student_{i+1:02d}"
            custom_names.append(name)
        scheduler.students = custom_names
    
    # Option to remove random seed for different schedules each run
    use_random = input("Do you want a different random schedule each time? (y/n): ").lower().strip() == 'y'
    
    if not use_random:
        import random
        random.seed(42)  # Reproducible results
    
    print("\nGenerating schedule...")
    if scheduler.generate_fair_schedule():
        print("✅ Valid schedule generated!")
        
        # Ask for output preferences
        show_detailed = input("\nShow detailed weekly schedule? (y/n): ").lower().strip() == 'y'
        show_summary = input("Show student summary? (y/n): ").lower().strip() == 'y'
        save_csv = input("Save to CSV file? (y/n): ").lower().strip() == 'y'
        
        if show_detailed:
            scheduler.print_schedule()
        
        if show_summary:
            scheduler.print_student_summary()
        
        if save_csv:
            filename = input("Enter CSV filename (or press Enter for 'student_schedule.csv'): ").strip()
            if not filename:
                filename = "student_schedule.csv"
            elif not filename.endswith('.csv'):
                filename += '.csv'
            scheduler.save_to_csv(filename)
        
        print("\n" + "="*80)
        print("SCHEDULE VALIDATION COMPLETE")
        print("✅ All constraints satisfied:")
        print("  - Each week has exactly 16 students")
        print("  - Station capacities are respected")
        print("  - Each student visits each station at least once")
        print("  - No student is assigned to multiple stations in the same week")
        
    else:
        print("❌ Failed to generate a valid schedule")


if __name__ == "__main__":
    main()
