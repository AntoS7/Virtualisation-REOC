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
RUN npm install express request yargs@17.7.2 systeminformation

ENV VIM_EMU_CMD="node gateway.js --local_ip \$IP_local_gi --local_port \$PORT_local_gi --local_name \$NAME_local_gi --remote_ip \$IP_REMOTE_server --remote_port \$PORT_remote_server --remote_name \$NAME_REMOTE_server"

CMD /bin/bash

