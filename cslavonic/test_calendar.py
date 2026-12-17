from cslavonic.calendar import get_julian_day, get_calendar, gregorian_to_julian,\
    julian_to_gregorian, day_of_the_week_str, indiction


def test1():
    jdn = get_julian_day(2016, 3, 30)
    assert jdn == 2457478

    date = get_calendar(jdn)
    assert date == (2016, 3, 30)

    date = get_calendar(jdn, julian=True)
    assert date == (2016, 3, 17)

    date = gregorian_to_julian(2016, 3, 30)
    assert date == (2016, 3, 17)

    date = julian_to_gregorian(2016, 3, 17)
    assert date == (2016, 3, 30)

    date = julian_to_gregorian(1582, 10, 5)
    assert date == (1582, 10, 15)

    date = julian_to_gregorian(1000, 10, 5)
    assert date == (1000, 10, 5)

    date = gregorian_to_julian(1582, 10, 15)
    assert date == (1582, 10, 5)

    date = gregorian_to_julian(1582, 10, 10)
    assert date == (1582, 10, 5)

    date = gregorian_to_julian(1582, 10, 6)
    assert date == (1582, 10, 5)

    date = gregorian_to_julian(1582, 10, 5)
    assert date == (1582, 10, 5)

    day = day_of_the_week_str(1582, 10, 4)
    assert day == 'Thursday'

    day = day_of_the_week_str(2016, 3, 30)
    assert day == 'Wednesday'

    day = day_of_the_week_str(1, 1, 1, from_julian_date=True)
    assert day == 'Saturday'


def test_indiction():
    indict = indiction(2016)
    assert indict == 6

    indict = indiction(2010)
    assert indict == 15
