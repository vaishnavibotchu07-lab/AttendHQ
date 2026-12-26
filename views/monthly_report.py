import calendar
import datetime
import streamlit as st
from views import render_top_bar


def _count_working_dats(year: int, month: int, exclude_sundays: bool, extra_holidays: int) -> dict:
    _, total_days = calendar.monthrange(year, month)
    sundays = sum(
        1
        for day in range(1, total_days + 1)
        if datetime.date(year, month, day).weekday() == 6
    )

    non_working = (sundays if exclude_sundays else 0) + \
        max(0, int(extra_holidays))
    working_days = max(0, total_days - non_working)

    return {
        "total_days": total_days,
        "sundays": sundays,
        "working_days": working_days,
    }


def render():
    render_top_bar("Monthky report")

    if not st.session_state.employees:
        st.info("No employess there to report")
        return

    today = datetime.date.today()
    col_y, col_m = st.columns(2)

    with col_y:
        year = int(st.number_input(
            "year",
            min_value=2020,
            max_value=2100,
            value=today.year,
            step=1))
    with col_m:
        month = int(
            st.selectbox(
                "month",
                options=list(range(1, 13)),
                index=today.month - 1,
                format_func=lambda m: datetime.date(200, m, 1).strftime("%B"),
            )
        )

        month_name = datetime.date(year, month, 1).strftime("%B %Y")

        st.subheader(f"Working Days - {month_name}")

        opt_col1, opt_col2 = st.columns(2)

        with opt_col1:
            exclude_sundays = st.checkbox(
                "exclude sunday", value=True
            )

        with opt_col2:
            extra_holidays = st.number_input(
                "additional holidays",
                min_value=0,
                max_value=31,
                value=0,
                step=1,
            )
        day_stats = _count_working_dats(
            year, month, exclude_sundays, extra_holidays)

        m1, m2, m3 = st.columns(3)

        m1.metric("Working days", day_stats["working_days"])
        m2.metric("Sundays in month", day_stats["sundays"])
        m3.metric("Total calender days", day_stats["total_days"])

        st.divider()

        st.subheader(f"Employee Attendence Summary - {month_name}")
        prefix = f"{year:04d}-{month:02d}-"
    matching_dates = [
        d for d in st.session_state.attendance.keys() if d.startswith(prefix)]

    report_rows = []
    for emp in st.session_state.employees:
        key = emp["Employee Key"]
        present_cnt = 0
        absent_cnt = 0
        leave_cnt = 0

        for d in matching_dates:
            status = st.session_state.attendance[d].get(key)
            if status == "Present":
                present_cnt += 1
            elif status == "Absent":
                absent_cnt += 1
            elif status == "Leave":
                leave_cnt += 1

        report_rows.append({
            "Name": emp["Name"],
            "Department": emp["Department"],
            "Present": present_cnt,
            "Absent": absent_cnt,
            "Leave": leave_cnt,
            "Working Days": day_stats["working_days"],
            "Total Marked": present_cnt + absent_cnt + leave_cnt,
        })

    st.dataframe(report_rows, use_container_width=True)
