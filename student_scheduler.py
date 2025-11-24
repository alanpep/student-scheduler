#!/usr/bin/env python3
"""
Student Station Scheduler

This program creates a schedule for 16 students across 4 stations over 15 weeks.
Each student must visit each station at least once during the 15 weeks.

Constraints:
- 16 students
- 15 weeks
- 4 stations with capacities: Station 1 (2), Station 2 (4), Station 3 (6), Station 4 (4)
- Total capacity per week: 16 students (perfect match)
- Each student must visit each station at least once
"""

import random
import csv
from collections import defaultdict
from typing import List, Dict, Set


class StudentScheduler:
    def __init__(self):
        self.num_students = 16
        self.num_weeks = 15
        self.stations = {
            1: 2,  # Station 1: capacity 2
            2: 4,  # Station 2: capacity 4
            3: 6,  # Station 3: capacity 6
            4: 4   # Station 4: capacity 4
        }
        self.students = [f"Student_{i+1:02d}" for i in range(self.num_students)]
        self.schedule = {}  # week -> station -> [students]
        
    def generate_schedule(self, max_attempts=1000):
        """Generate a schedule ensuring each student visits each station at least once."""
        for attempt in range(max_attempts):
            if self._try_generate_schedule():
                print(f"Schedule generated successfully on attempt {attempt + 1}")
                return True
        
        print(f"Failed to generate valid schedule after {max_attempts} attempts")
        return False
    
    def _try_generate_schedule(self):
        """Attempt to generate a valid schedule."""
        # Initialize schedule
        self.schedule = {}
        for week in range(1, self.num_weeks + 1):
            self.schedule[week] = {station: [] for station in self.stations.keys()}
        
        # Track student visits to stations
        student_station_visits = defaultdict(set)
        student_week_assignments = {}  # student -> week -> station
        
        # For each student, ensure they visit each station at least once
        # We'll use a greedy approach with backtracking
        return self._assign_students_greedy(student_station_visits, student_week_assignments)
    
    def _assign_students_greedy(self, student_station_visits, student_week_assignments):
        """Use a greedy approach to assign students to stations."""
        # First, ensure each student gets assigned to each station at least once
        student_required_stations = {}
        for student in self.students:
            student_required_stations[student] = set(self.stations.keys())
        
        # Create a priority list for assignments
        # Priority: students who need to visit certain stations first
        assignments = []
        
        # Generate all possible assignments first
        for week in range(1, self.num_weeks + 1):
            for student in self.students:
                for station in self.stations.keys():
                    assignments.append((week, student, station))
        
        # Shuffle to add randomness
        random.shuffle(assignments)
        
        # Try to make assignments ensuring constraints
        student_week_assignments = {}
        for student in self.students:
            student_week_assignments[student] = {}
        
        # Sort assignments by priority - prioritize students who need specific stations
        assignments.sort(key=lambda x: (
            len(student_required_stations[x[1]]),  # Students with fewer remaining required stations first
            x[0],  # Earlier weeks first
            -self.stations[x[2]]  # Larger capacity stations last
        ))
        
        assigned_count = 0
        for week, student, station in assignments:
            # Check if this assignment is valid
            if (len(self.schedule[week][station]) < self.stations[station] and
                student not in student_week_assignments and week not in student_week_assignments[student]):
                
                # Make the assignment
                self.schedule[week][station].append(student)
                student_week_assignments[student][week] = station
                student_station_visits[student].add(station)
                if station in student_required_stations[student]:
                    student_required_stations[student].remove(station)
                assigned_count += 1
                
                if assigned_count == self.num_students * self.num_weeks:
                    break
        
        # Check if all students are assigned to all weeks
        for student in self.students:
            if len(student_week_assignments[student]) != self.num_weeks:
                return False
        
        # Check if all students visited all stations
        for student in self.students:
            if len(student_station_visits[student]) != len(self.stations):
                return False
        
        return True
    
    def generate_fair_schedule(self):
        """Generate a systematic fair schedule using a balanced approach."""
        # Initialize schedule
        self.schedule = {}
        for week in range(1, self.num_weeks + 1):
            self.schedule[week] = {station: [] for station in self.stations.keys()}
        
        # Create assignment matrix: student -> week -> station
        student_assignments = {}
        for student in self.students:
            student_assignments[student] = {}
        
        # First, ensure each student visits each station at least once
        # We'll cycle through students and stations systematically
        
        # Track how many times each student has been assigned to each station
        student_station_count = {}
        for student in self.students:
            student_station_count[student] = {station: 0 for station in self.stations.keys()}
        
        # Calculate target visits per student per station
        total_assignments = self.num_weeks * self.num_students  # 15 * 16 = 240
        base_visits_per_student_per_station = 1  # minimum requirement
        remaining_assignments = total_assignments - (len(self.students) * len(self.stations))  # 240 - 64 = 176
        
        # Distribute extra assignments proportionally to station capacities
        station_total_capacity = sum(self.stations.values()) * self.num_weeks
        extra_assignments_per_station = {}
        for station, capacity in self.stations.items():
            station_weeks_capacity = capacity * self.num_weeks
            proportion = station_weeks_capacity / station_total_capacity
            extra_assignments_per_station[station] = int(remaining_assignments * proportion)
        
        # Adjust for rounding errors
        total_extra = sum(extra_assignments_per_station.values())
        if total_extra < remaining_assignments:
            # Add remaining to largest capacity station
            largest_station = max(self.stations.keys(), key=lambda x: self.stations[x])
            extra_assignments_per_station[largest_station] += remaining_assignments - total_extra
        
        # Calculate target visits for each student at each station
        target_visits = {}
        for student in self.students:
            target_visits[student] = {}
            for station in self.stations.keys():
                base = base_visits_per_student_per_station
                extra = extra_assignments_per_station[station] // len(self.students)
                # Distribute remainder
                if hash(student + str(station)) % len(self.students) < extra_assignments_per_station[station] % len(self.students):
                    extra += 1
                target_visits[student][station] = base + extra
        
        # Now assign students to weeks systematically
        for week in range(1, self.num_weeks + 1):
            week_assignments = self._assign_week(week, target_visits, student_station_count, student_assignments)
            
            # Apply assignments to schedule
            for student, station in week_assignments:
                self.schedule[week][station].append(student)
                student_station_count[student][station] += 1
                student_assignments[student][week] = station
        
        return self.validate_schedule()
    
    def _assign_week(self, week, target_visits, student_station_count, student_assignments):
        """Assign students to stations for a specific week."""
        # Create list of students not yet assigned this week
        available_students = [s for s in self.students if week not in student_assignments[s]]
        
        # Create assignment plan for this week
        week_plan = []
        station_remaining_capacity = dict(self.stations)
        
        # Priority assignment: students who need specific stations to meet minimums
        students_needing_stations = []
        for student in available_students:
            for station in self.stations.keys():
                if student_station_count[student][station] < 1:  # Haven't visited this station yet
                    students_needing_stations.append((student, station, 1))  # priority 1 (highest)
                elif student_station_count[student][station] < target_visits[student][station]:
                    students_needing_stations.append((student, station, 2))  # priority 2
        
        # Sort by priority, then by station capacity (assign to smaller capacity stations first)
        students_needing_stations.sort(key=lambda x: (x[2], self.stations[x[1]]))
        
        assigned_students = set()
        
        # Make priority assignments
        for student, station, priority in students_needing_stations:
            if (student not in assigned_students and 
                station_remaining_capacity[station] > 0):
                week_plan.append((student, station))
                assigned_students.add(student)
                station_remaining_capacity[station] -= 1
        
        # Fill remaining spots with available students
        remaining_students = [s for s in available_students if s not in assigned_students]
        
        # Create assignments for remaining students
        for student in remaining_students:
            # Find best station for this student (prefer stations they've visited least)
            best_station = None
            min_visits = float('inf')
            
            for station in self.stations.keys():
                if (station_remaining_capacity[station] > 0 and 
                    student_station_count[student][station] < min_visits):
                    min_visits = student_station_count[student][station]
                    best_station = station
            
            if best_station:
                week_plan.append((student, best_station))
                station_remaining_capacity[best_station] -= 1
        
        return week_plan
    
    def validate_schedule(self):
        """Validate that the schedule meets all constraints."""
        # Check that each week has exactly 16 students
        for week in range(1, self.num_weeks + 1):
            total_students = sum(len(self.schedule[week][station]) for station in self.stations.keys())
            if total_students != self.num_students:
                print(f"Week {week} has {total_students} students, expected {self.num_students}")
                return False
        
        # Check station capacities
        for week in range(1, self.num_weeks + 1):
            for station, capacity in self.stations.items():
                if len(self.schedule[week][station]) != capacity:
                    print(f"Week {week}, Station {station} has {len(self.schedule[week][station])} students, expected {capacity}")
                    return False
        
        # Check that each student appears exactly once per week
        for week in range(1, self.num_weeks + 1):
            week_students = []
            for station in self.stations.keys():
                week_students.extend(self.schedule[week][station])
            if len(week_students) != len(set(week_students)):
                print(f"Week {week} has duplicate students")
                return False
            if set(week_students) != set(self.students):
                print(f"Week {week} is missing some students")
                return False
        
        # Check that each student visits each station at least once
        student_station_visits = defaultdict(set)
        for week in range(1, self.num_weeks + 1):
            for station in self.stations.keys():
                for student in self.schedule[week][station]:
                    student_station_visits[student].add(station)
        
        for student in self.students:
            if len(student_station_visits[student]) != len(self.stations):
                missing_stations = set(self.stations.keys()) - student_station_visits[student]
                print(f"{student} hasn't visited stations: {missing_stations}")
                return False
        
        return True
    
    def print_schedule(self):
        """Print the schedule in a readable format."""
        print("\n" + "="*80)
        print("STUDENT STATION SCHEDULE")
        print("="*80)
        
        for week in range(1, self.num_weeks + 1):
            print(f"\nWEEK {week}:")
            print("-" * 40)
            for station in sorted(self.stations.keys()):
                students = self.schedule[week][station]
                print(f"Station {station} ({len(students)}/{self.stations[station]}): {', '.join(sorted(students))}")
    
    def save_to_csv(self, filename="student_schedule.csv"):
        """Save the schedule to a CSV file."""
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write header
            header = ['Week']
            for station in sorted(self.stations.keys()):
                for i in range(self.stations[station]):
                    header.append(f'Station_{station}_{i+1}')
            writer.writerow(header)
            
            # Write data
            for week in range(1, self.num_weeks + 1):
                row = [f'Week_{week}']
                for station in sorted(self.stations.keys()):
                    students = self.schedule[week][station]
                    # Pad with empty strings if needed
                    while len(students) < self.stations[station]:
                        students.append('')
                    row.extend(students)
                writer.writerow(row)
        
        print(f"\nSchedule saved to {filename}")
    
    def print_student_summary(self):
        """Print a summary of which stations each student visits."""
        print("\n" + "="*80)
        print("STUDENT STATION VISIT SUMMARY")
        print("="*80)
        
        student_visits = defaultdict(list)
        for week in range(1, self.num_weeks + 1):
            for station in self.stations.keys():
                for student in self.schedule[week][station]:
                    student_visits[student].append((week, station))
        
        for student in sorted(self.students):
            visits = sorted(student_visits[student])
            station_counts = defaultdict(int)
            for week, station in visits:
                station_counts[station] += 1
            
            print(f"\n{student}:")
            print(f"  Total visits: {len(visits)}")
            for station in sorted(self.stations.keys()):
                count = station_counts[station]
                print(f"  Station {station}: {count} visits")
            
            # Show week-by-week schedule
            visit_by_week = {week: station for week, station in visits}
            week_schedule = []
            for week in range(1, self.num_weeks + 1):
                week_schedule.append(f"W{week}:S{visit_by_week[week]}")
            print(f"  Schedule: {' '.join(week_schedule)}")


def main():
    """Main function to run the scheduler."""
    print("Student Station Scheduler")
    print("=" * 50)
    
    scheduler = StudentScheduler()
    
    # Generate schedule using the fair approach
    print("Generating schedule...")
    if scheduler.generate_fair_schedule():
        print("✅ Valid schedule generated!")
        
        # Display results
        scheduler.print_schedule()
        scheduler.print_student_summary()
        
        # Save to CSV
        scheduler.save_to_csv()
        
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
    # Set random seed for reproducible results (remove for truly random schedules)
    random.seed(42)
    main()
