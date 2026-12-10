
class MANOAPI:
    def __init__(self, api_client):
        self.api_client = api_client

    def deploy_gateway(self, gateway_config):
        """
        Deploys a new gateway using the provided configuration.

        :param gateway_config: A dictionary containing the gateway configuration.
        :return: Response from the API after deploying the gateway.
        """
        response = self.api_client.post('/gateways', json=gateway_config)
        return response.json()

    def get_gateway_status(self, gateway_id):
        """
        Retrieves the status of a specific gateway.

        :param gateway_id: The ID of the gateway to check.
        :return: Response from the API containing the gateway status.
        """
        response = self.api_client.get(f'/gateways/{gateway_id}/status')
        return response.json()

    def update_gateway(self, gateway_id, update_config):
        """
        Updates the configuration of an existing gateway.

        :param gateway_id: The ID of the gateway to update.
        :param update_config: A dictionary containing the updated configuration.
        :return: Response from the API after updating the gateway.
        """
        response = self.api_client.put(f'/gateways/{gateway_id}', json=update_config)
        return response.json()
    
    def delete_gateway(self, gateway_id):
        """
        Deletes a specific gateway.

        :param gateway_id: The ID of the gateway to delete.
        :return: Response from the API after deleting the gateway.
        """
        response = self.api_client.delete(f'/gateways/{gateway_id}')
        return response.json()

    def list_gateways(self):
        """
        Lists all deployed gateways.

        :return: Response from the API containing a list of gateways.
        """
        response = self.api_client.get('/gateways')
        return response.json()
    
    