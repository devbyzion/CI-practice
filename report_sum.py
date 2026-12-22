import xml.etree.ElementTree as ET
import os


def summarize_test_report(report_path):
    tree = ET.parse(report_path)
    root = tree.getroot()
    testsuite = root.find('testsuite')
    testcases = testsuite.findall('testcase')

    name = testsuite.attrib['name']
    total_errors = int(testsuite.attrib['errors'])
    total_failures = int(testsuite.attrib['failures'])
    total_skipped = int(testsuite.attrib['skipped'])
    total_tests = int(testsuite.attrib['tests'])
    total_time = float(testsuite.attrib['time'])
    total_timestamp = testsuite.attrib['timestamp']

    tests = []


    for test in testcases:
        test_name = test.attrib['name']
        test_time = float(test.attrib['time'])
        test_classname = test.attrib['classname']
        test_result = 'passed'
        if test.find('failure') is not None:
            test_result = 'failed'
        elif test.find('skipped') is not None:
            test_result = 'skipped'

        tests.append({
            'name': test_name,
            'time': test_time,
            'classname': test_classname,
            'result': test_result
        })


    summary = {
        'name': name,
        'total_errors': total_errors,
        'total_failures': total_failures,
        'total_skipped': total_skipped,
        'total_tests': total_tests,
        'total_time': total_time,
        'total_timestamp': total_timestamp,
        'tests': tests
    }


    return summary


def format_markdown(summary):
    mark = []
    mark.append(f"**Name:** {summary['name']}")
    mark.append(f"**Passed:** {summary['total_tests']}")
    mark.append(f"**Total Errors:** {summary['total_errors']}")
    mark.append(f"**Total Failures:** {summary['total_failures']}")
    mark.append(f"**Total Skipped:** {summary['total_skipped']}")
    mark.append(f"**Total Time:** {summary['total_time']}")
    mark.append(f"**Timestamp:** {summary['total_timestamp']}")


    for test in summary['tests']:
        mark.append(f"**Test Name:** {test['name']}")
        mark.append(f"**Test Time:** {test['time']}")
        mark.append(f"**Test Classname:** {test['classname']}")
        mark.append(f"**Test Result:** {test['result']}")
    return "\n".join(mark)

result = summarize_test_report('report.xml')

md = format_markdown(result)

summary_path = os.environ.get('GITHUB_STEP_SUMMARY')


if summary_path:
    with open(summary_path, 'a') as f:
        f.write(md + "\n")
else:
    print(md)
