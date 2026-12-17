
class ModelConfig:

    def __init__(self, name: str, version: int, learning_rate: float):

        # Public attribute: users can directly access and modify the name.
        self.name = name

        # Internal attribute: used by the read-only version property.
        self._version = version

        # Assign through the property setter.
        # This automatically validates the learning rate.
        self.learning_rate = learning_rate

        # Internal list for storing model evaluation metrics.
        self._metrics = []

    # READ-ONLY VERSION PROPERTY
    @property
    def version(self):
        # Return the internal version.
        # No setter means normal property assignment is not allowed.
        return self._version

    # LEARNING RATE GETTER
    @property
    def learning_rate(self):
        # Return the internally stored learning rate.
        return self._learning_rate

    # LEARNING RATE SETTER
    @learning_rate.setter
    def learning_rate(self, value: float):

        # Validate before updating the existing value.
        if value <= 0 or value > 1:
            raise ValueError(
                "Learning rate must be greater than 0 and at most 1."
            )

        # Store only valid values.
        self._learning_rate = value

    # ADD METRIC METHOD
    def add_metric(self, metric: str):

        # Reject empty or whitespace-only metric names.
        if not isinstance(metric, str) or not metric.strip():
            raise ValueError("Metric must be a non-empty string.")

        # Add the valid metric to the internal list.
        self._metrics.append(metric.strip())

    # READ-ONLY METRICS PROPERTY
    @property
    def metrics(self):

        # Return a tuple instead of the original list.
        # This prevents callers from modifying the internal list.
        return tuple(self._metrics)


# --------------------------------
# TESTING
# --------------------------------

config = ModelConfig(
    name="Fraud Detection",
    version=1,
    learning_rate=0.01
)

# Test public attributes and properties.
print("Name:", config.name)
print("Version:", config.version)
print("Learning Rate:", config.learning_rate)

# Add metrics.
config.add_metric("accuracy")
config.add_metric("precision")

print("Metrics:", config.metrics)

# Test valid learning rate assignment.
config.learning_rate = 0.5
print("Updated Learning Rate:", config.learning_rate)

# Test invalid learning rate assignment.
try:
    config.learning_rate = 1.5
except ValueError as error:
    print("Error:", error)

# Verify that the previous valid value remains unchanged.
print("Learning Rate After Error:", config.learning_rate)

# Test read-only version.
try:
    config.version = 2
except AttributeError as error:
    print("Error:", error)

# Test immutable metrics snapshot.
try:
    config.metrics.append("recall")
except AttributeError as error:
    print("Error:", error)
