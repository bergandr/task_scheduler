from crontab import CronTab

user = "andrewberger"


def set_cron(command, unit, interval):
    cron_tasks = CronTab(user=user)

    cronjob = cron_tasks.new(command=command)

    if unit == "minute":
        cronjob.minute.every(interval)
    elif unit == "hour":
        cronjob.minute.on(0)
        cronjob.hour.every(interval)
    elif unit == "day":
        cronjob.minute.on(0)
        cronjob.hour.on(0)
        cronjob.day.every(interval)
    else:
        return "error"

    # now update the cron
    try:
        cron_tasks.write()
        return "success"
    except:
        return "error"


def stop_cron(command):
    cron_tasks = CronTab(user=user)
    cronjob = cron_tasks.find_command(command)
    for job in cronjob:
        print(job)
        cron_tasks.remove(job)
    cron_tasks.write()
