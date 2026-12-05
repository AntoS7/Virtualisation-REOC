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
RUN npm install express request yargs systeminformation

ENV VIM_EMU_CMD="node server.js --local_ip \$IP_local --local_port \$PORT_local --local_name \$NAME_local & node application.js --remote_ip \$IP_REMOTE --remote_port \$PORT_remote --device_name \$NAME --send_period \$PERIOD"

CMD /bin/bash
