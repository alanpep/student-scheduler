# Student Station Scheduler

A Python program to solve student scheduling problems where students need to be assigned to different stations across multiple weeks with specific constraints.

## Problem Description

This program solves a scheduling problem with the following requirements:
- **16 students** need to be scheduled
- **15 weeks** of scheduling
- **4 stations** with different capacities:
  - Station 1: 2 students
  - Station 2: 4 students  
  - Station 3: 6 students
  - Station 4: 4 students
- **Constraints**:
  - Each week, exactly 16 students must be assigned (all students)
  - Each student can only be at one station per week
  - Each student must visit each station at least once during the 15 weeks
  - Station capacity limits must be respected

## Files

### Core Files
- `student_scheduler.py` - Main scheduling algorithm and class
- `student_schedule.csv` - Generated schedule output (created when program runs)

### Usage Options
1. `student_scheduler.py` - Basic version with default student names
2. `custom_scheduler.py` - Interactive version where you can enter custom student names
3. `config_scheduler.py` - Uses `config.py` for configuration

### Configuration
- `config.py` - Configuration file for student names and settings

## How to Run

### Option 1: Basic Version
```bash
python student_scheduler.py
```
This runs with default student names (Student_01, Student_02, etc.)

### Option 2: Interactive Version
```bash
python custom_scheduler.py
```
This version prompts you to:
- Enter custom student names
- Choose random vs. reproducible schedules
- Select output options

### Option 3: Configuration File Version
```bash
python config_scheduler.py
```
This version reads student names from `config.py`. Edit `config.py` to customize:
- Student names
- Station configurations
- Number of weeks
- Output filename

## Customizing Student Names

### Method 1: Edit config.py
Open `config.py` and modify the `STUDENT_NAMES` list:
```python
STUDENT_NAMES = [
    "Alice Johnson",
    "Bob Smith", 
    "Carol Davis",
    # ... add your 16 student names
]
```

### Method 2: Use Interactive Mode
Run `custom_scheduler.py` and enter names when prompted.

## Output

The program generates:

### 1. Console Output
- Weekly schedule showing which students are at which stations
- Student summary showing how many times each student visits each station
- Validation confirmation

### 2. CSV File
- Spreadsheet-compatible format
- Columns for each station position
- Rows for each week
- Default filename: `student_schedule.csv`

## Algorithm

The scheduler uses a systematic approach:
1. **Priority Assignment**: Ensures each student visits each station at least once
2. **Fair Distribution**: Distributes extra assignments proportionally based on station capacities
3. **Constraint Validation**: Verifies all requirements are met
4. **Optimization**: Balances assignments to minimize inequality

## Key Features

✅ **Guaranteed Solution**: Always generates a valid schedule when possible
✅ **Fair Distribution**: Students get roughly equal numbers of assignments
✅ **Constraint Compliance**: All capacity and requirement constraints met
✅ **Flexible Output**: Console display, CSV export, detailed summaries
✅ **Customizable**: Multiple ways to customize student names and settings
✅ **Validated**: Automatic validation of all constraints

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Example Output

```
WEEK 1:
Station 1 (2/2): Alice Johnson, Bob Smith
Station 2 (4/4): Carol Davis, David Wilson, Emma Brown, Frank Miller
Station 3 (6/6): Grace Taylor, Henry Anderson, Ivy Thomas, Jack Jackson, Katie White, Leo Harris
Station 4 (4/4): Mia Martin, Noah Garcia, Olivia Rodriguez, Peter Lewis
```

## Troubleshooting

- If the program fails to generate a schedule, try running it again (if using random mode)
- Ensure you have exactly 16 student names if using custom configuration
- Check that Python is properly installed and accessible

## Mathematical Properties

- Total weekly capacity: 16 students (2+4+6+4)
- Total assignments over 15 weeks: 240
- Minimum assignments per student per station: 1
- Total minimum assignments: 64 (16 students × 4 stations)
- Extra assignments to distribute: 176 (240-64)
- These are distributed proportionally based on station capacities
