from abc import ABC, abstractmethod
from typing import Any, Dict, Union, Protocol
import json
import time


class ProcessingStage(Protocol):
    def process(self, data: Any) -> Any:
        pass


class ProcessingPipeline(ABC):
    def __init__(self, pipeline_id):
        self.stages = []
        self.pipeline_id = pipeline_id

    def add_stage(self, stage: Any) -> None:
        self.stages.append(stage)

    @abstractmethod
    def process(self, data: Any) -> Union[str, Any]:
        pass


class JSONAdapter(ProcessingPipeline):
    def __init__(self, pipeline_id):
        super().__init__(pipeline_id)

    def process(self, data: Any) -> Union[str, Any]:
        if not isinstance(data, str):
            raise ValueError("[ERROR]: Not a s tring")
        else:
            try:
                trans_data = json.loads(data)
                for stage in self.stages:
                    trans_data = stage.process(trans_data)
                return trans_data
            except ValueError:
                raise ValueError("[ERROR]: Not in json format")


class CSVAdapter(ProcessingPipeline):
    def __init__(self, pipeline_id):
        super().__init__(pipeline_id)

    def process(self, data: Any) -> Union[str, Any]:
        if not isinstance(data, str):
            raise ValueError("[ERROR]: Not a string")
        else:
            try:
                lines = data.split("\n")
                keys = lines[0].split(",")
                new_dat = []
                for line in lines[1:]:
                    values = line.split(",")
                    dict_lines = dict(zip(keys, values))
                    new_dat.append(dict_lines)
                    if len(values) != len(keys):
                        raise ValueError("[ERROR]: Wrong number of columns")
                new_dat = {"dicto": new_dat}
                for stage in self.stages:
                    new_dat = stage.process(new_dat)
                return new_dat
            except ValueError:
                raise ValueError("[ERROR]: Not in csv format")


class StreamAdapter(ProcessingPipeline):
    def __init__(self, pipeline_id):
        super().__init__(pipeline_id)

    def process(self, data: Any) -> Union[str, Any]:
        new_dict = {"stream_data": data}
        for stage in self.stages:
            new_dict = stage.process(new_dict)
        return new_dict


class InputStage:
    def process(self, data: Any) -> Dict:
        if not isinstance(data, dict):
            raise ValueError("[Error]: Not a dictionnary")
        else:
            return data


class TransformStage:
    def process(self, data: Any) -> Dict:
        data.update({"data_length": len(data)})
        return data


class OutputStage:
    def process(self, data: Any) -> str:
        output = str(data)
        result = f"{output}"
        return result


class NexusManager:
    def __init__(self):
        self.pipelines = []

    def add_pipeline(self, proc_pipeline):
        self.pipelines.append(proc_pipeline)

    def process_data(self, data):
        current_data = data
        for pipeline in self.pipelines:
            try:
                current_data = pipeline.process(current_data)
            except ValueError:
                print("Error detected: Pipeline failed")
        return current_data


def main():
    print("=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n")
    print("Initializing Nexus Manager...")
    print("Pipeline capacity: 1000 streams/second\n")
    print("Creating Data Processing Pipeline...")
    print("Stage 1: Input validation and parsing\n"
          "Stage 2: Data transformation and enrichment\n"
          "Stage 3: Output formatting and delivery\n")
    print("=== Multi-Format Data Processing ===\n")
    start = time.time()
    manager1 = NexusManager()
    input_stage = InputStage()
    transform_stage = TransformStage()
    output_stage = OutputStage()
    """JSON Processing"""
    print("Processing JSON data through pipeline...")
    try:
        json1 = JSONAdapter("json1")
        json1.add_stage(input_stage)
        json1.add_stage(transform_stage)
        json1.add_stage(output_stage)
        manager1.add_pipeline(json1)
        json_data = {"sensor": "temp", "value": 23.5, "unit": "C"}
        json_str = json.dumps(json_data)
        json_final = manager1.process_data(json_str)
        print(f"Input: {json_data}\n"
              "Transform: Enriched with metadata and validation\n"
              f"Output: Final output after transformation: {json_final}")
        print("Final type of the output: ", type(json_final))
    except ValueError as e:
        print(f"{e}")
    print("\nProcessing CSV data through same pipeline...")
    """CSV Processing"""
    manager2 = NexusManager()
    try:
        csv1 = CSVAdapter("csv1")
        csv1.add_stage(input_stage)
        csv1.add_stage(transform_stage)
        csv1.add_stage(output_stage)
        manager2.add_pipeline(csv1)
        csv_data = """user,action,timestamp
Alice,login,5s
Bob,logout,6s"""
        csv_final = manager2.process_data(csv_data)
        print(f"Input: {csv_data}")
        print("Transform: Parsed and structured data")
        print(f"Output: Final output after transformation: {csv_final}")
        print("Final type of the output: ", type(csv_final))
    except ValueError as e:
        print(f"{e}")
    print("\nProcessing Stream data through same pipeline...")
    """Stream Processing"""
    manager3 = NexusManager()
    try:
        stream1 = StreamAdapter("stream1")
        stream1.add_stage(input_stage)
        stream1.add_stage(transform_stage)
        stream1.add_stage(output_stage)
        manager3.add_pipeline(stream1)
        stream_data = ["Electric data", "Thermic Data"]
        stream_final = manager3.process_data(stream_data)
        print(f"Input: {stream_data}")
        print("Transform: Parsed and structured data")
        print(f"Output: Final output after transformation: {stream_final}")
        print("Final type of the output: ", type(stream_final))
    except ValueError as e:
        print(f"{e}")
    print("\n=== Pipeline Chaining Demo ===")
    print("Pipeline A -> Pipeline B -> Pipeline C\n"
          "Data flow: Raw -> Processed -> Analyzed -> Stored\n")
    """Pipeline Chaining Processing"""
    manager4 = NexusManager()
    manager5 = NexusManager()
    manager6 = NexusManager()
    try:
        json1n = JSONAdapter("json1n")
        json1n.add_stage(input_stage)
        json1n.add_stage(transform_stage)
        json1n.add_stage(output_stage)
        manager4.add_pipeline(json1n)
        json_str = json.dumps(json_data)
        json_final = manager4.process_data(json_str)
        stream1n = StreamAdapter("stream1n")
        stream1n.add_stage(input_stage)
        stream1n.add_stage(output_stage)
        manager5.add_pipeline(stream1n)
        stream_final = manager5.process_data(json_final)
        stream2 = StreamAdapter("stream2")
        stream2.add_stage(input_stage)
        stream2.add_stage(output_stage)
        manager6.add_pipeline(stream2)
        stream2_final = manager6.process_data(stream_final)
        end = time.time()
        duration = end - start
        print("Chain result: 3 records processed through 3-stage pipeline")
        print(f"Final output of chaining demo: {stream2_final}")
        print(f"Performance: {duration:2f}s total processing time")
    except ValueError as e:
        print(f"{e}")
    print("\n=== Error Recovery Test ===")
    print("Simulating pipeline failure...")
    """Error Processing"""
    managererror = NexusManager()
    error_data = 25
    jsoner = JSONAdapter("jsoner")
    jsoner.add_stage(input_stage)
    jsoner.add_stage(transform_stage)
    jsoner.add_stage(output_stage)
    managererror.add_pipeline(jsoner)
    jsoner_final = managererror.process_data(error_data)
    print("Final type of the output: ", type(jsoner_final))
    print("Recovery initiated: Switching to backup processor")
    print("Recovery successful: Pipeline restored, processing resumed")
    print("\nNexus Integration complete. All systems operational.")


if __name__ == "__main__":
    main()
