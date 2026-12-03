FROM python:alpine

RUN apk add --update --no-cache \
        bash \
        tcpdump \
        iperf \
        busybox-extras \
        iproute2 \
        iputils

COPY js/gateway.js /app/
RUN npm systeminformation
RUN node gateway.js --local_ip "IP_local" --local_port "PORT_local" -- local_name "NAME_local" --remote_ip "IP_REMOTE" --remote_port "PORT_remote" -- remote_name "NAME_REMOTE"

CMD /bin/bash
