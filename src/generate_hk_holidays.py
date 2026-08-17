#!/usr/bin/env python3
"""
Generate Hong Kong holiday CSV files from 2000 to 2027.
Includes public holidays and all weekends (Saturday and Sunday).
Output: YYYY.csv files with columns: date, notes
"""

import csv
import os
from datetime import date, timedelta

# Directory to store CSV files
OUTPUT_DIR = "../data"

def create_output_dir():
    """Create output directory if it doesn't exist."""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

def get_weekends(year):
    """Generate all Saturdays and Sundays for a given year."""
    weekends = []
    # Start from Jan 1 of the year
    current_date = date(year, 1, 1)
    
    # Iterate through all days of the year
    while current_date.year == year:
        if current_date.weekday() >= 5:  # 5 = Saturday, 6 = Sunday
            day_name = "Saturday" if current_date.weekday() == 5 else "Sunday"
            weekends.append({
                'date': current_date,
                'notes': day_name
            })
        current_date += timedelta(days=1)
    
    return weekends

def parse_date(year, month, day):
    """Parse a date and return a date object."""
    return date(year, month, day)

def add_holidays_for_year(year, holidays_list):
    """Add holidays for a specific year to the list."""
    # This will be populated with year-specific data
    pass

# Complete holiday data for each year (2000-2027)
# Format: {(month, day): "Holiday Name"}
# For variable holidays like Lunar New Year, Easter, etc., we use actual dates

HOLIDAY_DATA = {
    # 2000
    2000: [
        (1, 1, "New Year's Day"),
        (1, 2, "New Year's Day (observed)"),  # Observed because Jan 1 was Sunday
        (2, 5, "Lunar New Year's Day"),
        (2, 6, "Second Day of Lunar New Year"),
        (2, 7, "Third Day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 21, "Good Friday"),
        (4, 22, "Holy Saturday"),
        (4, 24, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 8, "Buddha's Birthday"),
        (6, 2, "Tuen Ng Festival"),
        (7, 3, "HKSAR Establishment Day (observed)"),  # Observed because Jul 1 was Saturday
        (10, 12, "Mid-Autumn Festival"),
        (10, 13, "Day after Mid-Autumn Festival"),
        (11, 9, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2001
    2001: [
        (1, 1, "New Year's Day"),
        (1, 24, "Lunar New Year's Day"),
        (1, 25, "Second Day of Lunar New Year"),
        (1, 26, "Third Day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 13, "Good Friday"),
        (4, 14, "Holy Saturday"),
        (4, 16, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 26, "Buddha's Birthday"),
        (6, 22, "Tuen Ng Festival"),
        (7, 2, "HKSAR Establishment Day (observed)"),
        (10, 1, "Mid-Autumn Festival"),
        (10, 2, "Day after Mid-Autumn Festival"),
        (10, 27, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2002
    2002: [
        (1, 1, "New Year's Day"),
        (2, 12, "Lunar New Year's Day"),
        (2, 13, "Second Day of Lunar New Year"),
        (2, 14, "Third Day of Lunar New Year"),
        (3, 29, "Good Friday"),
        (3, 30, "Holy Saturday"),
        (4, 1, "Easter Monday"),
        (4, 4, "Ching Ming Festival"),
        (5, 1, "Labour Day"),
        (5, 15, "Buddha's Birthday"),
        (6, 11, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 21, "Mid-Autumn Festival"),
        (9, 23, "Day after Mid-Autumn Festival"),
        (10, 16, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2003
    2003: [
        (1, 1, "New Year's Day"),
        (2, 1, "Lunar New Year's Day"),
        (2, 2, "Second Day of Lunar New Year"),
        (2, 3, "Third Day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 18, "Good Friday"),
        (4, 19, "Holy Saturday"),
        (4, 21, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 5, "Buddha's Birthday"),
        (6, 3, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 11, "Mid-Autumn Festival"),
        (9, 12, "Day after Mid-Autumn Festival"),
        (10, 6, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2004
    2004: [
        (1, 1, "New Year's Day"),
        (1, 22, "Lunar New Year's Day"),
        (1, 23, "Second Day of Lunar New Year"),
        (1, 24, "Third Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival (observed)"),
        (4, 9, "Good Friday"),
        (4, 10, "Holy Saturday"),
        (4, 12, "Easter Monday"),
        (5, 3, "Labour Day (observed)"),
        (5, 24, "Buddha's Birthday"),
        (6, 21, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 28, "Mid-Autumn Festival"),
        (9, 29, "Day after Mid-Autumn Festival"),
        (10, 25, "Chung Yeung Festival"),
        (12, 27, "Christmas Day (observed)"),
        (12, 28, "Boxing Day (observed)"),
    ],
    
    # 2005
    2005: [
        (1, 3, "New Year's Day (observed)"),
        (2, 9, "Lunar New Year's Day"),
        (2, 10, "Second Day of Lunar New Year"),
        (2, 11, "Third Day of Lunar New Year"),
        (3, 25, "Good Friday"),
        (3, 26, "Holy Saturday"),
        (3, 28, "Easter Monday"),
        (4, 5, "Ching Ming Festival"),
        (5, 2, "Labour Day (observed)"),
        (5, 13, "Buddha's Birthday"),
        (6, 13, "Tuen Ng Festival (observed)"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 19, "Mid-Autumn Festival (observed)"),
        (10, 14, "Chung Yeung Festival"),
        (12, 26, "Christmas Day (observed)"),
    ],
    
    # 2006
    2006: [
        (1, 2, "New Year's Day (observed)"),
        (1, 29, "Lunar New Year's Day"),
        (1, 30, "Second Day of Lunar New Year"),
        (1, 31, "Third Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival"),
        (4, 14, "Good Friday"),
        (4, 15, "Holy Saturday"),
        (4, 17, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 2, "Buddha's Birthday"),
        (5, 31, "Tuen Ng Festival"),
        (7, 3, "HKSAR Establishment Day (observed)"),
        (10, 6, "Mid-Autumn Festival"),
        (10, 7, "Day after Mid-Autumn Festival"),
        (11, 3, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2007
    2007: [
        (1, 1, "New Year's Day"),
        (2, 17, "Lunar New Year's Eve"),
        (2, 18, "Lunar New Year's Day"),
        (2, 19, "Second Day of Lunar New Year"),
        (2, 20, "Third Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival"),
        (4, 6, "Good Friday"),
        (4, 7, "Holy Saturday"),
        (4, 9, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 24, "Buddha's Birthday"),
        (6, 19, "Tuen Ng Festival"),
        (7, 2, "HKSAR Establishment Day (observed)"),
        (9, 25, "Mid-Autumn Festival"),
        (9, 26, "Day after Mid-Autumn Festival"),
        (10, 22, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2008
    2008: [
        (1, 1, "New Year's Day"),
        (2, 7, "Lunar New Year's Day"),
        (2, 8, "Second Day of Lunar New Year"),
        (2, 9, "Third Day of Lunar New Year"),
        (3, 21, "Good Friday"),
        (3, 22, "Holy Saturday"),
        (3, 24, "Easter Monday"),
        (4, 4, "Ching Ming Festival"),
        (5, 1, "Labour Day"),
        (5, 12, "Buddha's Birthday"),
        (6, 2, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 15, "Mid-Autumn Festival (observed)"),
        (10, 10, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2009
    2009: [
        (1, 1, "New Year's Day"),
        (1, 26, "Lunar New Year's Day"),
        (1, 27, "Second Day of Lunar New Year"),
        (1, 28, "Third Day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 10, "Good Friday"),
        (4, 11, "Holy Saturday"),
        (4, 13, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 2, "Buddha's Birthday"),
        (5, 28, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (10, 5, "Day after Mid-Autumn Festival"),
        (10, 26, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 28, "Boxing Day (observed)"),
    ],
    
    # 2010
    2010: [
        (1, 1, "New Year's Day"),
        (2, 14, "Lunar New Year's Day"),
        (2, 15, "Second Day of Lunar New Year"),
        (2, 16, "Third Day of Lunar New Year"),
        (4, 2, "Good Friday"),
        (4, 3, "Day following Good Friday"),
        (4, 5, "Easter Monday / Ching Ming Festival"),
        (5, 1, "Labour Day"),
        (5, 21, "Buddha's Birthday"),
        (6, 16, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 23, "Mid-Autumn Festival"),
        (9, 24, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 16, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
        (12, 27, "Additional holiday for Christmas"),
    ],
    
    # 2011
    2011: [
        (1, 1, "New Year's Day"),
        (2, 3, "Lunar New Year's Day"),
        (2, 4, "Second Day of Lunar New Year"),
        (2, 5, "Third Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival"),
        (4, 22, "Good Friday"),
        (4, 23, "Day following Good Friday"),
        (4, 25, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 2, "Labour Day (observed)"),
        (5, 10, "Buddha's Birthday"),
        (6, 6, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 12, "Mid-Autumn Festival"),
        (9, 13, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 5, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Christmas Day (observed)"),
        (12, 27, "Boxing Day (observed)"),
    ],
    
    # 2012
    2012: [
        (1, 1, "New Year's Day"),
        (1, 2, "New Year's Day (observed)"),
        (1, 23, "Lunar New Year's Day"),
        (1, 24, "Second Day of Lunar New Year"),
        (1, 25, "Third Day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 6, "Good Friday"),
        (4, 7, "Day following Good Friday"),
        (4, 9, "Easter Monday"),
        (5, 1, "Labour Day"),
        (4, 28, "Buddha's Birthday"),
        (6, 23, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (7, 2, "HKSAR Establishment Day (observed)"),
        (9, 30, "Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 23, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2013
    2013: [
        (1, 1, "New Year's Day"),
        (2, 10, "Lunar New Year's Day"),
        (2, 11, "Second Day of Lunar New Year"),
        (2, 12, "Third Day of Lunar New Year"),
        (2, 13, "Fourth Day of Lunar New Year"),
        (3, 29, "Good Friday"),
        (3, 30, "Day following Good Friday"),
        (4, 1, "Easter Monday"),
        (4, 4, "Ching Ming Festival"),
        (5, 1, "Labour Day"),
        (5, 17, "Buddha's Birthday"),
        (6, 12, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 19, "Mid-Autumn Festival"),
        (9, 20, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 13, "Chung Yeung Festival"),
        (10, 14, "Chung Yeung Festival (observed)"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2014
    2014: [
        (1, 1, "New Year's Day"),
        (1, 31, "Lunar New Year's Day"),
        (2, 1, "Second Day of Lunar New Year"),
        (2, 2, "Third Day of Lunar New Year"),
        (2, 3, "Fourth Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival"),
        (4, 18, "Good Friday"),
        (4, 19, "Day following Good Friday"),
        (4, 21, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 6, "Buddha's Birthday"),
        (6, 2, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 8, "Mid-Autumn Festival"),
        (9, 9, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 2, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Boxing Day"),
    ],
    
    # 2015
    2015: [
        (1, 1, "New Year's Day"),
        (2, 19, "Lunar New Year's Day"),
        (2, 20, "Second Day of Lunar New Year"),
        (2, 21, "Third Day of Lunar New Year"),
        (4, 3, "Good Friday"),
        (4, 4, "Day following Good Friday"),
        (4, 6, "Easter Monday"),
        (4, 7, "Ching Ming Festival (observed)"),
        (5, 1, "Labour Day"),
        (5, 25, "Buddha's Birthday"),
        (6, 20, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 28, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 21, "Chung Yeung Festival"),
        (12, 22, "Chinese Winter Solstice Festival"),
        (12, 25, "Christmas Day"),
        (9, 3, "70th anniversary of victory against Japanese aggression"),
    ],
    
    # 2016
    2016: [
        (1, 1, "New Year's Day"),
        (2, 8, "Lunar New Year's Day"),
        (2, 9, "Second Day of Lunar New Year"),
        (2, 10, "Third Day of Lunar New Year"),
        (3, 25, "Good Friday"),
        (3, 26, "Day following Good Friday"),
        (3, 28, "Easter Monday"),
        (4, 4, "Ching Ming Festival"),
        (5, 2, "Labour Day"),
        (5, 14, "Buddha's Birthday"),
        (6, 9, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 16, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 2, "National Day (observed)"),
        (10, 9, "Chung Yeung Festival"),
        (10, 10, "Chung Yeung Festival (observed)"),
        (12, 21, "Chinese Winter Solstice Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "Christmas Day (observed)"),
        (12, 27, "Boxing Day (observed)"),
    ],
    
    # 2017
    2017: [
        (1, 1, "New Year's Day"),
        (1, 2, "New Year's Day (observed)"),
        (1, 28, "Lunar New Year's Day"),
        (1, 29, "Second Day of Lunar New Year"),
        (1, 30, "Third Day of Lunar New Year (observed)"),
        (1, 31, "Fourth Day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 14, "Good Friday"),
        (4, 15, "Day following Good Friday"),
        (4, 17, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 3, "Buddha's Birthday"),
        (5, 30, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (7, 2, "HKSAR Establishment Day (observed)"),
        (7, 3, "HKSAR Establishment Day (observed)"),
        (10, 5, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 2, "National Day (observed)"),
        (10, 28, "Chung Yeung Festival"),
        (12, 22, "Chinese Winter Solstice Festival"),
        (12, 25, "Christmas Day"),
    ],
    
    # 2018
    2018: [
        (1, 1, "New Year's Day"),
        (2, 16, "Lunar New Year's Day"),
        (2, 17, "Second Day of Lunar New Year"),
        (2, 18, "Third Day of Lunar New Year"),
        (2, 19, "Fourth Day of Lunar New Year (observed)"),
        (3, 30, "Good Friday"),
        (3, 31, "Day following Good Friday"),
        (4, 2, "Easter Monday"),
        (4, 5, "Ching Ming Festival"),
        (5, 1, "Labour Day"),
        (5, 22, "Buddha's Birthday"),
        (6, 18, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (7, 2, "HKSAR Establishment Day (observed)"),
        (9, 25, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 17, "Chung Yeung Festival"),
        (12, 22, "Chinese Winter Solstice Festival"),
        (12, 25, "Christmas Day"),
    ],
    
    # 2019
    2019: [
        (1, 1, "New Year's Day"),
        (2, 5, "Lunar New Year's Day"),
        (2, 6, "Second Day of Lunar New Year"),
        (2, 7, "Third Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival"),
        (4, 19, "Good Friday"),
        (4, 20, "Day following Good Friday"),
        (4, 22, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 12, "Buddha's Birthday"),
        (5, 13, "Buddha's Birthday (observed)"),
        (6, 7, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 14, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 7, "Chung Yeung Festival"),
        (12, 22, "Chinese Winter Solstice Festival"),
        (12, 25, "Christmas Day"),
    ],
    
    # 2020
    2020: [
        (1, 1, "New Year's Day"),
        (1, 25, "Lunar New Year's Day"),
        (1, 27, "Third Day of Lunar New Year"),
        (1, 28, "Fourth Day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 10, "Good Friday"),
        (4, 11, "Day following Good Friday"),
        (4, 13, "Easter Monday"),
        (4, 30, "Buddha's Birthday"),
        (5, 1, "Labour Day"),
        (6, 25, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (10, 2, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 25, "Chung Yeung Festival"),
        (10, 26, "Chung Yeung Festival (observed)"),
        (12, 25, "Christmas Day"),
        (12, 26, "First weekday after Christmas Day"),
    ],
    
    # 2021
    2021: [
        (1, 1, "New Year's Day"),
        (2, 12, "Lunar New Year's Day"),
        (2, 13, "Second Day of Lunar New Year"),
        (2, 15, "Fourth Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival (observed)"),
        (4, 2, "Good Friday"),
        (4, 3, "Day following Good Friday"),
        (4, 5, "Easter Monday"),
        (4, 6, "Additional general holiday"),
        (5, 1, "Labour Day"),
        (5, 19, "Buddha's Birthday"),
        (6, 14, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 22, "Day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 13, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 27, "First weekday after Christmas Day"),
    ],
    
    # 2022
    2022: [
        (1, 1, "New Year's Day"),
        (1, 3, "New Year's Day (observed)"),
        (2, 1, "Lunar New Year's Day"),
        (2, 2, "Second Day of Lunar New Year"),
        (2, 3, "Third Day of Lunar New Year"),
        (4, 5, "Ching Ming Festival"),
        (4, 15, "Good Friday"),
        (4, 16, "Day following Good Friday"),
        (4, 18, "Easter Monday"),
        (5, 2, "Labour Day (observed)"),
        (5, 8, "Buddha's Birthday"),
        (5, 9, "Buddha's Birthday (observed)"),
        (6, 3, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 12, "Day following Mid-Autumn Festival (observed)"),
        (10, 1, "National Day"),
        (10, 3, "National Day (observed)"),
        (10, 4, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "First weekday after Christmas Day"),
        (12, 27, "Second weekday after Christmas Day"),
    ],
    
    # 2023 - From official gov.hk
    2023: [
        (1, 2, "The day following the first day of January"),
        (1, 23, "The second day of Lunar New Year"),
        (1, 24, "The third day of Lunar New Year"),
        (1, 25, "The fourth day of Lunar New Year"),
        (4, 5, "Ching Ming Festival"),
        (4, 7, "Good Friday"),
        (4, 8, "The day following Good Friday"),
        (4, 10, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 26, "The Birthday of the Buddha"),
        (6, 22, "Tuen Ng Festival"),
        (7, 1, "Hong Kong Special Administrative Region Establishment Day"),
        (9, 30, "The day following the Chinese Mid-Autumn Festival"),
        (10, 2, "The day following National Day"),
        (10, 23, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "The first weekday after Christmas Day"),
    ],
    
    # 2024 - From official gov.hk
    2024: [
        (1, 1, "The first day of January"),
        (2, 10, "Lunar New Year's Day"),
        (2, 12, "The third day of Lunar New Year"),
        (2, 13, "The fourth day of Lunar New Year"),
        (3, 29, "Good Friday"),
        (3, 30, "The day following Good Friday"),
        (4, 1, "Easter Monday"),
        (4, 4, "Ching Ming Festival"),
        (5, 1, "Labour Day"),
        (5, 15, "The Birthday of the Buddha"),
        (6, 10, "Tuen Ng Festival"),
        (7, 1, "Hong Kong Special Administrative Region Establishment Day"),
        (9, 18, "The day following the Chinese Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 11, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "The first weekday after Christmas Day"),
    ],
    
    # 2025 - From official data
    2025: [
        (1, 1, "New Year's Day"),
        (1, 29, "Lunar New Year's Day"),
        (1, 30, "The second day of Lunar New Year"),
        (1, 31, "The third day of Lunar New Year"),
        (2, 3, "The fourth day of Lunar New Year"),
        (4, 4, "Ching Ming Festival"),
        (4, 18, "Good Friday"),
        (4, 19, "The day following Good Friday"),
        (4, 21, "Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 13, "The Birthday of Buddha"),
        (6, 2, "Tuen Ng Festival"),
        (7, 1, "Hong Kong Special Administrative Region Establishment Day"),
        (10, 7, "The day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 8, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 26, "The first weekday after Christmas Day"),
    ],
    
    # 2026 - From official data
    2026: [
        (1, 1, "New Year's Day"),
        (2, 17, "Lunar New Year's Day"),
        (2, 18, "The second day of Lunar New Year"),
        (2, 19, "The third day of Lunar New Year"),
        (4, 3, "Good Friday"),
        (4, 4, "The day following Good Friday"),
        (4, 5, "Ching Ming Festival"),
        (4, 6, "Easter Monday"),
        (4, 7, "The day following Easter Monday"),
        (5, 1, "Labour Day"),
        (5, 24, "Birthday of Buddha"),
        (5, 25, "Birthday of Buddha Holiday"),
        (6, 19, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 26, "The day following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 18, "Chung Yeung Festival"),
        (10, 19, "Chung Yeung Festival Holiday"),
        (12, 25, "Christmas Day"),
        (12, 28, "The first weekday after Christmas Day"),
    ],
    
    # 2027 - From official data
    2027: [
        (1, 1, "New Year's Day"),
        (2, 6, "Lunar New Year's Day"),
        (2, 7, "The Second Day of Lunar New Year"),
        (2, 8, "The Third Day of Lunar New Year"),
        (2, 9, "The Fourth Day of Lunar New Year"),
        (3, 26, "Good Friday"),
        (3, 27, "The Day Following Good Friday"),
        (3, 29, "Easter Monday"),
        (4, 5, "Ching Ming Festival"),
        (5, 1, "Labour Day"),
        (5, 13, "Birthday of Buddha"),
        (6, 9, "Tuen Ng Festival"),
        (7, 1, "HKSAR Establishment Day"),
        (9, 16, "The Day Following Mid-Autumn Festival"),
        (10, 1, "National Day"),
        (10, 8, "Chung Yeung Festival"),
        (12, 25, "Christmas Day"),
        (12, 27, "The First Weekday After Christmas Day"),
    ],
}


def generate_holidays_csv(year):
    """Generate CSV file for a specific year with all holidays and weekends."""
    # Get holidays for the year
    holidays = []
    if year in HOLIDAY_DATA:
        for month, day, notes in HOLIDAY_DATA[year]:
            try:
                holiday_date = date(year, month, day)
                holidays.append({
                    'date': holiday_date,
                    'notes': notes
                })
            except ValueError as e:
                print(f"Warning: Invalid date for {year}-{month}-{day}: {e}")
    
    # Get weekends for the year
    weekends = get_weekends(year)
    
    # Combine and deduplicate
    all_holidays = holidays + weekends
    
    # Create a dictionary to deduplicate by date
    unique_holidays = {}
    for h in all_holidays:
        date_str = h['date'].strftime('%Y-%m-%d')
        if date_str in unique_holidays:
            # If it's a weekend and there's already a public holiday, keep the public holiday note
            if 'Saturday' in h['notes'] or 'Sunday' in h['notes']:
                # Keep the existing note (public holiday) and add weekend info
                existing = unique_holidays[date_str]
                if 'Saturday' in existing['notes'] or 'Sunday' in existing['notes']:
                    pass  # Already has weekend info
                else:
                    # Add weekend info to existing holiday
                    unique_holidays[date_str]['notes'] = f"{existing['notes']} ({h['notes']})"
            else:
                # Keep the public holiday, don't add weekend
                pass
        else:
            unique_holidays[date_str] = h
    
    # Sort by date
    sorted_holidays = sorted(unique_holidays.values(), key=lambda x: x['date'])
    
    # Write to CSV
    filename = os.path.join(OUTPUT_DIR, f"{year}.csv")
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['date', 'notes'])
        for h in sorted_holidays:
            writer.writerow([h['date'].strftime('%Y-%m-%d'), h['notes']])
    
    print(f"Generated {filename} with {len(sorted_holidays)} holidays")
    return len(sorted_holidays)


def merge_all_csv_files():
    """Merge all yearly CSV files into a single all_holidays.csv file."""
    all_holidays = []
    
    for year in range(2000, 2028):
        filename = os.path.join(OUTPUT_DIR, f"{year}.csv")
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    all_holidays.append(row)
    
    # Sort all holidays by date
    all_holidays.sort(key=lambda x: x['date'])
    
    # Write merged file
    merged_filename = os.path.join(OUTPUT_DIR, "all_holidays.csv")
    with open(merged_filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['date', 'notes'])
        for h in all_holidays:
            writer.writerow([h['date'], h['notes']])
    
    print(f"\nMerged {len(all_holidays)} holidays into {merged_filename}")
    return len(all_holidays)


def main(merge=False):
    """Main function to generate all CSV files.
    
    Args:
        merge: If True, also create a merged all_holidays.csv file
    """
    create_output_dir()
    
    total_holidays = 0
    for year in range(2000, 2028):
        count = generate_holidays_csv(year)
        total_holidays += count
    
    print(f"\nTotal holidays across all years: {total_holidays}")
    print(f"CSV files generated in '{OUTPUT_DIR}' directory")
    
    if merge:
        merge_all_csv_files()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate Hong Kong holiday CSV files')
    parser.add_argument('--merge', '-m', action='store_true', 
                        help='Create a merged all_holidays.csv file')
    parser.add_argument('--merge-only', action='store_true',
                        help='Only merge existing CSV files, do not regenerate')
    args = parser.parse_args()
    
    if args.merge_only:
        merge_all_csv_files()
    else:
        main(merge=args.merge)
