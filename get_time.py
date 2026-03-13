# -*- coding: utf-8 -*-
from datetime import datetime, time
from zoneinfo import ZoneInfo

def get_start_end_utc_time(bj_start_time:int = 8,bj_end_time:int = 20):
    """输入北京时区的时间点，自动转变为当前日期下的UTC时间点。默认为早上八点和晚上八点的时间点。"""
    # 定义时区
    beijing_tz = ZoneInfo('Asia/Shanghai')
    utc_tz = ZoneInfo('UTC')

    # 获取当前北京时间
    now_beijing = datetime.now(beijing_tz)

    # 当天日期
    today = now_beijing.date()

    # 构造当天北京时间 08:00 和 20:00
    start_beijing = datetime.combine(today, time(bj_start_time, 0), tzinfo=beijing_tz)
    end_beijing   = datetime.combine(today, time(bj_end_time, 0), tzinfo=beijing_tz)

    # 转换为 UTC 时间
    start_utc = start_beijing.astimezone(utc_tz)
    end_utc   = end_beijing.astimezone(utc_tz)

    # 格式化为所需字符串
    start_time_utc = start_utc.strftime('%Y-%m-%dT%H:%M:%SZ')
    end_time_utc   = end_utc.strftime('%Y-%m-%dT%H:%M:%SZ')

    return start_time_utc,end_time_utc

def utc2beijing_time(utc_str, fmt='%Y-%m-%d %H:%M:%S'):
    """将UTC时间转为北京时间"""
    dt_naive = datetime.strptime(utc_str.replace('Z', ''), '%Y-%m-%dT%H:%M:%S')
    dt_utc = dt_naive.replace(tzinfo=ZoneInfo('UTC'))
    dt_beijing = dt_utc.astimezone(ZoneInfo('Asia/Shanghai'))
    return dt_beijing.strftime(fmt)



if __name__ == "__main__":
    start_time_utc,end_time_utc = get_start_end_utc_time()
    print("UTC时间：",start_time_utc,end_time_utc)


    start_time_bj = utc2beijing_time(start_time_utc)
    end_time_bj = utc2beijing_time(end_time_utc)

    print("北京时间：",start_time_bj,end_time_bj)
