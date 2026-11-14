#!/bin/sh

# CGI response header
printf "Content-Type: application/json\r\n\r\n"

# Read system uptime
uptime_seconds=$(cut -d. -f1 /proc/uptime)

# Read CPU statistics (first measurement)
read cpu user nice system idle iowait irq softirq steal rest < /proc/stat
total1=$((user + nice + system + idle + iowait + irq + softirq + steal))
idle1=$((idle + iowait))

# Wait one second
sleep 1

# Read CPU statistics (second measurement)
read cpu user nice system idle iowait irq softirq steal rest < /proc/stat
total2=$((user + nice + system + idle + iowait + irq + softirq + steal))
idle2=$((idle + iowait))

# Calculate CPU usage
cpu_usage=$(awk -v t1="$total1" -v t2="$total2" \
-v i1="$idle1" -v i2="$idle2" \
'BEGIN {
    if (t2 == t1) print 0
    else printf "%.1f", 100 * (1 - (i2-i1)/(t2-t1))
}')

# Read memory information
memory=$(awk '
/MemTotal:/ {total=$2}
/MemAvailable:/ {available=$2}
END {
    used=total-available
    percent=100*used/total
    printf "%d %d %.1f", total, available, percent
}' /proc/meminfo)

set -- $memory
mem_total=$1
mem_available=$2
mem_usage=$3

# Return JSON data
printf '{\n'
printf '  "hostname": "%s",\n' "$(hostname)"
printf '  "architecture": "%s",\n' "$(uname -m)"
printf '  "uptime_seconds": %s,\n' "$uptime_seconds"
printf '  "cpu_usage_percent": %s,\n' "$cpu_usage"
printf '  "memory_total_kb": %s,\n' "$mem_total"
printf '  "memory_available_kb": %s,\n' "$mem_available"
printf '  "memory_usage_percent": %s\n' "$mem_usage"
printf '}\n'
