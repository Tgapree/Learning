int distanceThreshold = 0;
int cm = 0;
int inches = 0;

long readUltrasonicDistance (int triggerPin, int echoPin)
{
    pinMode(triggerPin,OUTPUT); 
    digitalwrite(triggerPin,Low);
    depayMicroseconds(2);

    digitalwrite(triggerPin,HIGH);
    depayMicroseconds(10);
    digitalwrite(triggerPin,LOW);
    pinMode(echoPin,INPUT);

    return pulseIn(echoPin,HIGH);
}

void setup()
{
    Serial.begin(9600);
    pinMode(2,OUTPUT);
    pinMode(3,OUTPUT);
    pinMode(4,OUTPUT);
}

void loop()
{
    distanceThreshold= 350;
    cm = 0.0173 * readUltrasonicDistance(7,7);
    inches = (cm/2.54);
    

}
