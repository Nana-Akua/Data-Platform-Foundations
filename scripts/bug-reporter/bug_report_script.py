#!/usr/bin/env python
# coding: utf-8



# import libraries
import pandas as pd



# saving data as a dataframe
raw_bug_data = pd.read_csv("beta_reports.csv")


# creating a list of unique measures
category_types = raw_bug_data['category'].unique()
os_version_types = raw_bug_data['os_version'].unique()
dates = raw_bug_data['date_submitted'].unique()
severity_types = raw_bug_data['severity'].unique()


# function that counts the occurence of the bugs per category
def bug_category():
    report_counter = {}
    cat_col = raw_bug_data['category']
    for x, item in enumerate(cat_col):
        if item not in report_counter:
            report_counter[item] = 0

        report_counter[item] += 1
    sorted_counter = sorted(report_counter.items(), key=lambda item: item[1], reverse=True)[:5]
    return sorted_counter


# emerging issue flagger
def spike_flag():
    report_counter = {}
    spike_flag = {}
    os_col = raw_bug_data['os_version']
    cat_col = raw_bug_data['category']
    date_col = raw_bug_data['date_submitted']

    for x, issue in enumerate(cat_col):
        if issue not in report_counter:
            report_counter[issue] = {}

        if os_col[x] not in report_counter[issue]:
            report_counter[issue][os_col[x]] = {}

        if date_col[x] not in report_counter[issue][os_col[x]]:
            report_counter[issue][os_col[x]][date_col[x]] = 0

        report_counter[issue][os_col[x]][date_col[x]] += 1

        # checking for spikes
        if report_counter[issue][os_col[x]][date_col[x]] >= 10:
            if issue not in spike_flag:
                spike_flag[issue] = {}

            if os_col[x] not in spike_flag[issue]:
                spike_flag[issue][os_col[x]] = {}

            if date_col[x] not in spike_flag[issue][os_col[x]]:
               spike_flag[issue][os_col[x]][date_col[x]] = {}

            spike_flag[issue][os_col[x]][date_col[x]]['spike'] = True
        else:
            pass

    return spike_flag


# function that counts device model and critical bugs
def critical_bug_counter():
    critical_counter = {}
    device_col = raw_bug_data['device_model']
    severity_col = raw_bug_data['severity']
    for x, device in enumerate(device_col):
        if severity_col[x] == "critical":
            if device in critical_counter:
                critical_counter[device] += 1
            else:
                critical_counter[device] = 1
        else:
            pass
    return critical_counter

#generate a report
def generate_report():
    top_categories = bug_category()
    critical_by_device = critical_bug_counter()
    spikes = spike_flag()

    print("=== Top 5 Reported Categories ===")
    for category, count in top_categories:
        print(f"{category}: {count}")

    print("=== Critical Bugs by Device ===")
    for device, count in critical_by_device.items():
        print(f"{device}: {count}")

    print("=== Spike Alerts ===")
    for issue, os_version in spikes.items():
        for os_version, dates in os_version.items():
            for dates, details in dates.items():
                print(f"{issue} / {os_version} / {dates}: SPIKE")



if __name__ == "__main__":
    generate_report()




