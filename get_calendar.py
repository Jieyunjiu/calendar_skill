# -*- coding: utf-8 -*-
import requests
from datetime import datetime,timezone
from get_time import get_start_end_utc_time,utc2beijing_time
from config import settings

# 后续开启，每次启用都会提供一个token，token有接近48h的时间，暂时直接赋值，避免重复获取token触发等待。
from get_access_token import access_token

def get_calendar_folders(v_name):
    """
    获取日历文件夹列表 calendar_id
    https://mailhelp.aliyun.com/openapi/index.html#/operations/alimailpb_alimail_mailagent_open_CalendarService_ListCalendars

    """

    url = f"https://alimail-cn.aliyuncs.com/v2/users/{v_name}/calendars"

    querystring = {}

    headers = {'Content-Type': 'application/json', 'Authorization': 'bearer ' + str(access_token)}

    response = requests.request("GET", url, headers=headers)

    return response.json()["calendars"]


def get_calendar_view(v_name, v_calendar_id, querystring = None):
    """
    查询日历视图
    https://mailhelp.aliyun.com/openapi/index.html#/operations/alimailpb_alimail_mailagent_open_EventService_EventView

    """

    url = f"https://alimail-cn.aliyuncs.com/v2/users/{v_name}/calendars/{v_calendar_id}/eventsview"

    headers = {'Content-Type': 'application/json', 'Authorization': 'bearer ' + str(access_token)}

    response = requests.request("GET", url, headers=headers, params=querystring)

    return response.json()["events"]


def main(email_account:str,bj_start_time:int = settings.start_time,bj_end_time:int = settings.end_time):
    """
    输入邮箱，返回当天时间点范围内的日程安排。

    email_account : 输入用户邮箱
    bj_start_time : 北京开始时间点,默认为北京时间早上八点
    bj_end_time : 北京结束时间点，默认为北京时间晚上八点
    """
    # 获取日历列表
    # 根据账号查询当前账号的日历文件夹列表
    list_calendars = get_calendar_folders(email_account)

    # 根据需要选择日历
    # 通过日历文件夹列表选取序号id （一般日历文件夹只有1个，故切片[0]获取日历文件夹，并取出ID方便后续查询传参）
    calendar_id = list_calendars[0]["id"]  # 按需修改

    # 获取UTC格式的时间点
    start_time,end_time = get_start_end_utc_time(bj_start_time,bj_end_time)

    # 构造检索参数，必要的时间段
    time_range = {"startTime": start_time, "endTime": end_time}
    list_events = get_calendar_view(email_account, calendar_id, time_range)
    if len(list_events) > 0:
        for events in list_events:
            if not events["isCancelled"]:
                # 获取subject日程主题
                print(f"日程主题：{events["subject"]}")
                print(f"日程开始时间：{utc2beijing_time(events["startUtc"]["time"])}")
                print("")
        print('查询日历视图event_id完成')



if __name__ == "__main__":
    email_account = settings.email_account
    main(email_account)

