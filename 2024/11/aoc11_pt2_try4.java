import java.io.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicLong;

class StoneBlinker {

    private List<Long> readStonesFromFile(String filename) throws IOException {
        List<Long> stones = new ArrayList<>();
        try (BufferedReader reader = new BufferedReader(new FileReader(filename))) {
            String line;
            while ((line = reader.readLine()) != null) {
                for (String numStr : line.trim().split("\\s+")) {
                    try {
                        stones.add(Long.parseLong(numStr));
                    } catch (NumberFormatException e) {
                        System.err.println("Warning: Unable to parse integer from '" + numStr + "'. Skipping.");
                    }
                }
            }
        }
        return stones;
    }

    private void writeStonesToFile(String filename, List<Long> processedStones) throws IOException {
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(filename))) {
            for (Long stone : processedStones) {
                writer.write(stone + " ");
            }
        }
    }

    public List<Long> blink(List<Long> stones, int blinks, int batchSize) {
        List<Long> result = new ArrayList<>();
        for (int batchStart = 0; batchStart < stones.size(); batchStart += batchSize) {
            List<Long> batch = stones.subList(batchStart, Math.min(batchStart + batchSize, stones.size()));
            result.addAll(processBatch(batch, blinks));
        }
        return result;
    }

    private List<Long> processBatch(List<Long> batch, int blinks) {
        List<Long> result = new ArrayList<>(batch);
        AtomicLong current = new AtomicLong();

        for (int i = 0; i < blinks; i++) {
            List<Long> temp = new ArrayList<>(result.size());
            int stoneCounter = 0;
            for (Long stone : result) {
                stoneCounter++;
                current.set(stone);
                if (current.get() == 0) {
                    current.set(1L);
                } else if (String.valueOf(current).length() % 2 == 0) {
                    String stoneStr = current.toString();
                    int halfLength = stoneStr.length() / 2;
                    long firstHalf = Long.parseLong(stoneStr.substring(0, halfLength));
                    long secondHalf = Long.parseLong(stoneStr.substring(halfLength));
                    current.set(firstHalf);
                    temp.add(secondHalf);
                } else {
                    current.set(current.get() * 2024L);
                }
                temp.add(current.get());
            }
            System.out.printf("Blink %d completed for %d stones.%n", i + 1, stoneCounter);
            result = temp;
        }
        return result;
    }

    public static void main(String[] args) {
        StoneBlinker blinker = new StoneBlinker();
        String inputFilename = "aoc11.text"; // Replace with your input file name
        String outputFilename = "aoc11-output.text"; // Replace with desired output file name
        int blinks = 75; // Number of blinks
        int batchSize = 1000; // Control size of each batch

        try {
            List<Long> stones = blinker.readStonesFromFile(inputFilename);
            List<Long> processed = blinker.blink(stones, blinks, batchSize);
            blinker.writeStonesToFile(outputFilename, processed);
            System.out.println("Processing completed. Results written to " + outputFilename);
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
