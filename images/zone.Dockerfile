FROM python:alpine

RUN apk add --update --no-cache \
        bash \
        nodejs \
        npm \
        tcpdump \
        iperf \
        busybox-extras \
        iproute2 \
        iputils

WORKDIR /app/
COPY js/gateway.js /app/
COPY js/device.js /app/
RUN npm install express request yargs systeminformation

ENV VIM_EMU_CMD="node gateway.js --local_ip \$IP_local --local_port \$PORT_local_gt --local_name \$NAME_local_gt --remote_ip \$IP_REMOTE --remote_port \$PORT_remote_gt --remote_name \$NAME_REMOTE_gt & node device.js --local_ip \$IP_local --local_port \$PORT_local_d --local_name \$NAME_local_d --remote_ip \$IP_REMOTE --remote_port \$PORT_remote_d --remote_name \$NAME_REMOTE_d --send_period \$PERIOD"

CMD /bin/bash
