export interface Cart {
    id: number;
    user_id: string;
    productId: number;
    productName: string;
    price: number;
    quantity: number;
    imgUrl: string;
}