from pipecat.processors.frame_processor import (
    FrameProcessor,
    FrameDirection
)
from pipecat.frames.frames import Frame

from pipecat.pipeline.pipeline import Pipeline

import asyncio

from pipecat.pipeline.worker import PipelineWorker
from pipecat.workers.runner import WorkerRunner

from pipecat.transports.local.audio import (
    LocalAudioTransport,
    LocalAudioTransportParams
)

from pipecat.pipeline.worker import PipelineParams
from pipecat.frames.frames import InputAudioRawFrame

import wave

from pipecat.frames.frames import OutputAudioRawFrame

class ProcessorA(FrameProcessor):

    def __init__(self):
        super().__init__()
        self.test_audio_sent = False

    async def process_frame(self, frame: Frame, direction: FrameDirection):
        await super().process_frame(frame, direction)

        if isinstance(frame, InputAudioRawFrame) and not self.test_audio_sent:

            self.test_audio_sent = True

            with wave.open(
                r"C:\Users\swara\Downloads\voice-to-voice\sounds\converted_sounds\input_001.wav",
                "rb"
            ) as audio_file:

                audio_bytes = audio_file.readframes(audio_file.getnframes())
                sample_rate = audio_file.getframerate()
                channels = audio_file.getnchannels()

            output_frame = OutputAudioRawFrame(
                audio=audio_bytes,
                sample_rate=sample_rate,
                num_channels=channels
            )

            await self.push_frame(output_frame, FrameDirection.DOWNSTREAM)

        await self.push_frame(frame, direction)

class ProcessorB(FrameProcessor):

    def __init__(self):
        super().__init__()
        self.frame_count = 0

    async def process_frame(self, frame: Frame, direction: FrameDirection):
        await super().process_frame(frame, direction)

        if isinstance(frame, InputAudioRawFrame):
            self.frame_count += 1

            if self.frame_count % 50 == 0:
                print(f"Processor B received {self.frame_count} audio frames")

        await self.push_frame(frame, direction)



async def main():

    transport = LocalAudioTransport(
    LocalAudioTransportParams(
    audio_in_enabled=True,
    audio_in_sample_rate=16000,
    audio_in_channels=1,

    audio_out_enabled=True,
    audio_out_sample_rate=24000,
    audio_out_channels=1
)
)
    pipeline = Pipeline(
        [
            transport.input(),
            ProcessorA(),
            ProcessorB(),
            transport.output()
        ]
    )
    worker = PipelineWorker(
    pipeline,
    params=PipelineParams(
        audio_in_sample_rate=16000
    )
)

    @worker.event_handler("on_pipeline_started")
    async def on_pipeline_started(worker, frame):
        print("Pipeline started. Microphone is active!")
    runner = WorkerRunner()

    await runner.add_workers(worker)

    await runner.run()



if __name__ == "__main__":

    asyncio.run(main())

