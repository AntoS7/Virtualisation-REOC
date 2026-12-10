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
COPY js/server.js /app/
COPY js/application.js /app/
RUN npm install express request yargs@17.7.2 systeminformation

ENV VIM_EMU_CMD="node server.js --local_ip \$IP_local_server --local_port \$PORT_local_server --local_name \$NAME_local_server & node application.js --remote_ip \$IP_REMOTE_application --remote_port \$PORT_remote_application --device_name \$NAME_device_application --send_period \$PERIOD_application"

CMD /bin/bash
