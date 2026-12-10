# Copyright (c) 2015 SONATA-NFV and Paderborn University
# ALL RIGHTS RESERVED.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# Neither the name of the SONATA-NFV, Paderborn University
# nor the names of its contributors may be used to endorse or promote
# products derived from this software without specific prior written
# permission.
#
# This work has been performed in the framework of the SONATA project,
# funded by the European Commission under Grant number 671517 through
# the Horizon 2020 and 5G-PPP programmes. The authors would like to
# acknowledge the contributions of their colleagues of the SONATA
# partner consortium (www.sonata-nfv.eu).
import logging
import time
from mininet.log import setLogLevel
from emuvim.dcemulator.net import DCNetwork
from emuvim.api.rest.rest_api_endpoint import RestApiEndpoint
from emuvim.api.openstack.openstack_api_endpoint import OpenstackApiEndpoint

logging.basicConfig(level=logging.INFO)
setLogLevel('info')  # set Mininet loglevel
logging.getLogger('werkzeug').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.base').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.compute').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.keystone').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.nova').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.neutron').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.heat').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.heat.parser').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.glance').setLevel(logging.DEBUG)
logging.getLogger('api.openstack.helper').setLevel(logging.DEBUG)


def wait_for_http(node, port, path):
    url = 'http://127.0.0.1:{}{}'.format(port, path)
    for _ in range(50):
        status = node.cmd(
            'wget -q -O /dev/null {}; echo $?'.format(url)
        ).strip()
        output = node.cmd(
            'wget -q -O /dev/null {}; '
            'printf "\\n__HTTP_STATUS__%s__\\n" "$?"'.format(url)
        )
        if '__HTTP_STATUS__0__' in output:
            return
            
    log = node.cmd('cat /tmp/node.js.log')
    raise RuntimeError(
        '{} did not answer at {}:\n{}'.format(node.name, url, log)
    )


def start_container_app(container):
    container.cmd('bash -c "$VIM_EMU_CMD" >/tmp/node.js.log 2>&1 &')


def create_topology():
    net = DCNetwork(monitor=False, enable_learning=True)

    dc1 = net.addDatacenter("dc1")
    # add OpenStack-like APIs to the emulated DC
    api1 = OpenstackApiEndpoint("0.0.0.0", 6001)
    api1.connect_datacenter(dc1)
    api1.start()
    api1.connect_dc_network(net)
    # add the command line interface endpoint to the emulated DC (REST API)
    rapi1 = RestApiEndpoint("0.0.0.0", 5001)
    rapi1.connectDCNetwork(net)
    rapi1.connectDatacenter(dc1)
    rapi1.start()

    #info('*** Adding docker containers\n')
    server = net.addDocker('server', ip='10.0.0.5', dimage='server:latest',
        environment={
            'IP_local_server': '10.0.0.5',
            'PORT_local_server': '8000',
            'NAME_local_server': 'server',
            'IP_REMOTE_application': '10.0.0.5',
            'PORT_remote_application': '8000',
            'NAME_device_application': 'device_zone1',
            'PERIOD_application': '5000'
        })
    gi = net.addDocker('gi', ip='10.0.0.4', dimage='gateway_int:latest', ##vérification de l'ip nécessaire
        environment={
            'IP_local_gi': '10.0.0.4',
            'PORT_local_gi': '8001',
            'NAME_local_gi': 'gi',
            'IP_REMOTE_server': '10.0.0.5',
            'PORT_remote_server': '8000',
            'NAME_REMOTE_server': 'server'
        })
    zone1 = net.addDocker('zone1', ip='10.0.0.1', dimage='zone:latest',
        environment={
            'IP_local_gateway': '10.0.0.1',
            'PORT_local_gateway': '8001',
            'NAME_local_gateway': 'gateway_zone1',
            'IP_REMOTE_gi': '10.0.0.4',
            'PORT_remote_gi': '8001',
            'NAME_REMOTE_gi': 'gi',
            'IP_local_device': '10.0.0.1',
            'PORT_local_device': '8002',
            'NAME_local_device': 'device_zone1',
            'IP_REMOTE_gateway': '10.0.0.1',
            'PORT_remote_gateway': '8001',
            'NAME_REMOTE_gateway': 'gateway_zone1',
            'PERIOD_device': '5000'
        })
    zone2 = net.addDocker('zone2', ip='10.0.0.2', dimage='zone:latest',
        environment={
            'IP_local_gateway': '10.0.0.2',
            'PORT_local_gateway': '8001',
            'NAME_local_gateway': 'gateway_zone2',
            'IP_REMOTE_gi': '10.0.0.4',
            'PORT_remote_gi': '8001',
            'NAME_REMOTE_gi': 'gi',
            'IP_local_device': '10.0.0.2',
            'PORT_local_device': '8002',
            'NAME_local_device': 'device_zone2',
            'IP_REMOTE_gateway': '10.0.0.2',
            'PORT_remote_gateway': '8001',
            'NAME_REMOTE_gateway': 'gateway_zone2',
            'PERIOD_device': '5000'
        })
    zone3 = net.addDocker('zone3', ip='10.0.0.3', dimage='zone:latest',
        environment={
            'IP_local_gateway': '10.0.0.3',
            'PORT_local_gateway': '8001',
            'NAME_local_gateway': 'gateway_zone3',
            'IP_REMOTE_gi': '10.0.0.4',
            'PORT_remote_gi': '8001',
            'NAME_REMOTE_gi': 'gi',
            'IP_local_device': '10.0.0.3',
            'PORT_local_device': '8002',
            'NAME_local_device': 'device_zone3',
            'IP_REMOTE_gateway': '10.0.0.3',
            'PORT_remote_gateway': '8001',
            'NAME_REMOTE_gateway': 'gateway_zone3',
            'PERIOD_device': '5000'
        })

    #info('*** Adding switch\n')
    s1 = net.addSwitch('s1')
    s2 = net.addSwitch('s2')

    #info('*** Creating links\n')
    net.addLink(dc1,s2)
    net.addLink(gi,s2)
    net.addLink(server,s2)
    net.addLink(s1,s2)
    net.addLink(zone1,s1)
    net.addLink(zone2,s1)
    net.addLink(zone3,s1)

    net.start()
    try:
        start_container_app(server)
        wait_for_http(server, 8000, '/ping')

        start_container_app(gi)
        wait_for_http(gi, 8001, '/ping')

        for zone, device_name in (
            (zone1, 'device_zone1'),
            (zone2, 'device_zone2'),
            (zone3, 'device_zone3')
        ):
            start_container_app(zone)
            wait_for_http(zone, 8001, '/ping')
            wait_for_http(server, 8000, '/device/{}'.format(device_name))

        net.CLI()
    finally:
        net.stop()


def main():
    create_topology()


if __name__ == '__main__':
    main()
