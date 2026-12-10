//lec 12
import java.util.Arrays;
public class aearch_elemnts_from_arry_and_give_output {
    public static int[] searchall(int[] arr, int element) {


        int n = arr.length;
        int[] output = new int[n + 1];
        int j = 0;
        for (int i = 0; i < n; i++) {
            if (arr[i] == element) {
                output[j] = i;
                j++;
            }
        }

        output[j] = -1;
        return output;
    }
    public static void main(String[] args) {
        int arr[] = {5, 6, 7, 2, 7, 3, 7, 4};
        int[] output = searchall(arr, 7);
        System.out.println(Arrays.toString(arr));
        output = searchall(arr, 7);
        for (int j = 0; output[j] != -1; j++) {
            System.out.println(output[j] + ",");
        }

    }
}


