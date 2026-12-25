import re
pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
try:
    with open("sample_auth.log","r") as file :
        print("log opened sucessfully !")
        failed_counts = {}
        for line in file:
            if "Failed password" in line:
                print("MATCH:",line)
                match=re.search(pattern, line)
                if match:
                    ip = match.group()
                    failed_counts[ip] = failed_counts.get(ip, 0) + 1
        print(failed_counts)
        sorted_ips=sorted(failed_counts.items(), key=lambda x: x[1], reverse=True)
        report_lines = [' '*15+"SECURITY LOG REPORT ",
                        "_"*50,
    f"{'IP':<18} {'COUNT':<10} STATUS",]
        
        print("=== SECURITY LOG REPORT ===")
        print("IP\t\tCOUNT\t     STATUS")
        for ip,count in sorted_ips:
            if count>=5:
                status = '[HIGH RISK]'
            elif count>=3:
                status = '[SUSPICIOUS]'
            else:
                status = '[NORMAL]'
            print(f"{ip:<10}\t  {count}\t {status}")
            report_lines.append(f"{ip:<18} {count:<10} {status}")
        report_text = "\n".join(report_lines)
        with open("report.txt", "w") as out:
                out.write(report_text)
except FileNotFoundError:
    print("File is missing !,\n check the Directory/file Tree !")
