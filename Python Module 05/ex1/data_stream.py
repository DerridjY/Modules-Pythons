from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataStream(ABC):
    """Abstract class base for data streams."""
    def __init__(self, stream_id):
        """Initialize a stream ID."""
        self.stream_id = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        """Process a batch of data."""
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter data with or without optional criteria."""
        pass

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return statistics of the stream."""
        pass


class SensorStream(DataStream):
    """Stream for environmental sensor data."""
    def __init__(self, stream_id):
        """Initialize sensor related values"""
        super().__init__(stream_id)
        self.read_count = 0
        self.tot_temp = 0
        self.tot_hum = 0
        self.tot_press = 0
        self.crit_count = 0

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter sensor data with or without the critical criteria."""
        if not isinstance(data_batch, list):
            raise ValueError("[ERROR]: Please send a list")
        filtered_batch = []
        for val in data_batch:
            if not isinstance(val, dict):
                continue
            if not all(k in val for k in ("temp", "hum", "press")):
                continue
            if not all(isinstance(val[k], (int, float))
                       for k in ("temp", "hum", "press")):
                continue
            if not (-20 < val["temp"] < 100 and
                    0 <= val["hum"] <= 100 and 500 < val["press"] < 4000):
                continue
            if criteria == "critical":
                if val["temp"] > 35 or val["hum"] > 80 or val["press"] > 2000:
                    filtered_batch.append(val)
            elif criteria is None:
                filtered_batch.append(val)
            else:
                raise ValueError("[ERROR]: Unknown criteria")
        return filtered_batch

    def process_batch(self, data_batch: List[Any]) -> str:
        """Update totals and return a summary of processed sensor data."""
        if len(data_batch) == 0:
            return "The batch is empty, nothing to read"
        self.read_count += len(data_batch)
        for val in data_batch:
            self.tot_temp += val["temp"]
            self.tot_hum += val["hum"]
            self.tot_press += val["press"]
            if val["temp"] > 35 or val["hum"] > 80 or val["press"] > 2000:
                self.crit_count += 1
        temp_avg = self.tot_temp / self.read_count
        hum_avg = self.tot_hum / self.read_count
        press_avg = self.tot_press / self.read_count
        result = f"{self.read_count} readings processed, avg temp:\
{temp_avg:.2f}, avg hum: {hum_avg:.2f}, avg press: {press_avg:.2f}"
        return result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return statistics for the sensor stream."""
        try:
            temp_avg = self.tot_temp / self.read_count
            hum_avg = self.tot_hum / self.read_count
            press_avg = self.tot_press / self.read_count
            res_batch = {"stream_id": self.stream_id,
                         "type": "Environmental Data",
                         "total readings": self.read_count,
                         "avg temp": temp_avg,
                         "avg hum": hum_avg,
                         "press avg": press_avg,
                         "critical readings": self.crit_count}
            return res_batch
        except ZeroDivisionError:
            raise ValueError("No reading available")


class TransactionStream(DataStream):
    """Stream for financial transactions."""
    def __init__(self, stream_id):
        """Initialize transaction related values."""
        super().__init__(stream_id)
        self.read_count = 0
        self.buys = 0
        self.sells = 0
        self.big_trans = 0

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter transactions with or without the large criteria."""
        if not isinstance(data_batch, list):
            raise ValueError("[ERROR]: Please send a list")
        filtered_batch = []
        for val in data_batch:
            if not isinstance(val, dict):
                continue
            if "buy" not in val and "sell" not in val:
                continue
            if "buy" in val:
                if not isinstance(val["buy"], (int, float)):
                    continue
                if not (1 < val["buy"] < 10000):
                    continue
                if criteria is None:
                    filtered_batch.append(val)
                elif criteria == "large":
                    if val["buy"] > 5000:
                        filtered_batch.append(val)
                else:
                    raise ValueError("[ERROR]: Unknown criteria")
            elif "sell" in val:
                if not isinstance(val["sell"], (int, float)):
                    continue
                if not (1 <= val["sell"] <= 10000):
                    continue
                if criteria is None:
                    filtered_batch.append(val)
                elif criteria == "large":
                    if val["sell"] > 5000:
                        filtered_batch.append(val)
                else:
                    raise ValueError("[ERROR]: Unknown criteria")
        return filtered_batch

    def process_batch(self, data_batch: List[Any]) -> str:
        """Update totals and return a summary of processed transactions."""
        if len(data_batch) == 0:
            return "The batch is empty, nothing to read"
        self.read_count += len(data_batch)
        net_flow = 0
        for val in data_batch:
            if "buy" in val:
                self.buys += val["buy"]
                if val["buy"] > 5000:
                    self.big_trans += 1
            if "sell" in val:
                self.sells += val["sell"]
                if val["sell"] > 5000:
                    self.big_trans += 1
        net_flow = self.buys - self.sells
        result = f"{self.read_count} operations, net flow: {net_flow}"
        return result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return statistics for the transaction stream."""
        net_flow = self.buys - self.sells
        res_batch = {"stream_id": self.stream_id,
                     "type": "Financial Data",
                     "total readings": self.read_count,
                     "net flow": net_flow,
                     "large readings": self.big_trans}
        return res_batch


class EventStream(DataStream):
    """Stream for system events."""
    def __init__(self, stream_id):
        """Initialize events related values."""
        super().__init__(stream_id)
        self.read_count = 0
        self.error = 0

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter events with or without the error criteria"""
        if not isinstance(data_batch, list):
            raise ValueError("[ERROR]: Please send a list")
        filtered_batch = []
        for val in data_batch:
            if "event" not in val:
                continue
            if not isinstance(val["event"], str):
                continue
            if criteria is None:
                filtered_batch.append(val)
            elif criteria == "error":
                if val["event"] == "error":
                    filtered_batch.append(val)
            else:
                raise ValueError("[ERROR]: Unknown criteria")
        return filtered_batch

    def process_batch(self, data_batch: List[Any]) -> str:
        """Update error and return a summary of events."""
        if len(data_batch) == 0:
            return "The batch is empty, nothing to read"
        self.read_count += len(data_batch)
        for val in data_batch:
            if val["event"] == "error":
                self.error += 1
        if self.error > 1:
            result = f"{self.read_count} events, {self.error} errors detected"
        else:
            result = f"{self.read_count} events, {self.error} error detected"
        return result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return statistics for the event stream."""
        res_batch = {"stream_id": self.stream_id,
                     "type": "System Events",
                     "total readings": self.read_count,
                     "error reading": self.error}
        return res_batch


class StreamProcessor:
    """Handles batch processing of streams."""
    def __init__(self, stream):
        """Attach a stream."""
        self.stream = stream

    def treatment(self, batch, criteria):
        """Filter, process, and collect batch's stats."""
        try:
            filtered_batch = self.stream.filter_data(batch, criteria)
            processed_batch = self.stream.process_batch(filtered_batch)
            stats = self.stream.get_stats()
            return processed_batch, stats
        except ValueError as e:
            print(f"Processing failed: {e}")


def main():
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")
    """Sensor"""
    print("Initializing Sensor Stream...")
    batch1 = [
            {"temp": 25, "hum": 50, "press": 2010},
            {"temp": 40, "hum": 85, "press": 2950},
            {"temp": 30, "hum": 60, "press": 1020}
            ]
    criteria = "critical"
    sensor1 = SensorStream("SENSOR_001")
    processor = StreamProcessor(sensor1)
    processed_sens1, statss1 = processor.treatment(batch1, criteria)
    filtered_batchs = sensor1.filter_data(batch1, criteria)
    formatted_batch = ", ".join(f"[temp:{val['temp']}, humidity:{val['hum']}, \
pressure:{val['press']}]"for val in filtered_batchs)
    print(f"Stream ID: {statss1['stream_id']}, Type: {statss1['type']}")
    print(f"Processing sensor batch: {formatted_batch}")
    print(f"Sensor analysis: {processed_sens1}")
    """Transaction"""
    print("\nInitializing Transaction Stream...")
    batch2 = [
              {"buy": 7500},
              {"sell": 150},
              {"buy": 75},
              {"sell": 5001}
              ]
    criteriat = "large"
    trans1 = TransactionStream("TRANS_001")
    processort = StreamProcessor(trans1)
    processed_trans1, statst1 = processort.treatment(batch2, criteriat)
    filt_batcht = trans1.filter_data(batch2, criteriat)
    formatted_batcht = ", ".join(f"[buy: {val['buy']}]" if "buy" in val else
                                 f"[sell: {val['sell']}]"
                                 for val in filt_batcht)
    print(f"Stream ID: {statst1['stream_id']}, Type: {statst1['type']}")
    print(f"Processing transaction batch: {formatted_batcht}")
    print(f"Transaction analysis: {processed_trans1}")
    """Events"""
    print("\nInitializing Event Stream...")
    batch3 = [
             {"event": "login"},
             {"event": "error"},
             {"event": "logout"}
             ]
    criteriae = None
    event1 = EventStream("EVENT_001")
    processore = StreamProcessor(event1)
    processed_event1, statse1 = processore.treatment(batch3, criteriae)
    filt_batche = event1.filter_data(batch3, criteriae)
    formatted_batche = ", ".join(f"{val['event']}" for val in filt_batche)
    print(f"Stream ID: {statse1['stream_id']}, Type: {statst1['type']}")
    print(f"Processing event batch: [{formatted_batche}]")
    print(f"Event analysis: {processed_event1}")
    """Polymorphic"""
    print("\n=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...\n")
    print("Batch 1 Results:")
    read = statss1['total readings']
    print(f"- Sensor data: {read} readings processed")
    read = statst1['total readings']
    print(f"- Transaction data: {read} operations processed")
    read = statse1['total readings']
    print(f"- Event data: {read} events processed")
    print("\nStream filtering active: High-priority data only")
    crit = statss1['critical readings']
    large = statst1['large readings']
    print(f"Filtered results: {crit} critical sensor alerts, \
{large} large transaction")
    print("\nAll streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    main()
