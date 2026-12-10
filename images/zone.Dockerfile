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
RUN npm install express request yargs@17.7.2 systeminformation

ENV VIM_EMU_CMD="node gateway.js --local_ip \$IP_local_gateway --local_port \$PORT_local_gateway --local_name \$NAME_local_gateway --remote_ip \$IP_REMOTE_gi --remote_port \$PORT_remote_gi --remote_name \$NAME_REMOTE_gi & until wget -q -O /dev/null http://127.0.0.1:\$PORT_local_gateway/ping; do sleep 0.2; done; node device.js --local_ip \$IP_local_device --local_port \$PORT_local_device --local_name \$NAME_local_device --remote_ip \$IP_REMOTE_gateway --remote_port \$PORT_remote_gateway --remote_name \$NAME_REMOTE_gateway --send_period \$PERIOD_device"

CMD /bin/bash
