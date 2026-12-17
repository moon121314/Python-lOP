class ModelDeployment:
    def __init__(self, name:str, version: int):
        
        
        self.name = name
        self.version = version
        self._status = "pending"
        
        
    @property
    def version(self):
        return self._version

    @version.setter
    def version(self, value: int):
        self._version = value
        
    @property
    def status(self):
        return self._status
        
    def deploy(self):
            
        if self._status != "pending":
            raise RuntimeError(
                "Model cannot be deployed"
                )
                
        self._status = "running"
            
    def stop(self):
            
        if self._status != "running":
            raise RuntimeError(
                    "Model is not running"
                )
        self._status = "stopped"
            
            


deployment = ModelDeployment("Fraud Detection", 1)

deployment.deploy()

print(deployment.status)

deployment.stop()

print(deployment.status)