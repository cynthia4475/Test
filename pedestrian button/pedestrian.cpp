// north traffic light
int N_red =4;
int N_yellow =5;
int N_green =6;

//pushbutton

int buttonpin =2

void setup(){ 
    //pins set to be output
    pinMode(N-red,OUTPUT);
    pinMode(N-yellow,OUTPUT);
    pinMode(N-green,OUTPUT);
    pinMode(buttonpin,INPUT_PULLUP);
}

void loop()
// buttonpush pressed
// turn on the red lights
int buttonState=digitalRead(buttonpin); //LOW-not pressed HIGH- pressed
if (buttonstate == LOW)

{   digitalWrite(N-green,LOW);
    digitalWrite(N-yellow,LOW);
    digitalWrite(N-red,HIGH);
delay(6000)

}




