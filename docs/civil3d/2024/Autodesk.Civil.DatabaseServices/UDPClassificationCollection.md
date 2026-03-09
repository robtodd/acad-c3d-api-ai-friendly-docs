This class encapsulates the collection of all UDPClassification objects in the current drawing.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesUDPClassificationCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class UDPClassificationCollection : IEnumerable<UDPClassification>
```

#### VB

```
Public Class UDPClassificationCollection
	Implements IEnumerable(Of UDPClassification)
```

#### C++

```
public ref class UDPClassificationCollection : IEnumerable<UDPClassification^>
```

The UDPClassificationCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/09d3d601-8a7d-64af-c09d-dfcf314a7a97.htm) | Gets the number of UDPClassification objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d3b8a86d-8a5d-4533-4835-6c62ca8087f2.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5cbc1618-f1d6-f8e9-0e01-d837f4992031.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7e89fbef-32c2-937e-c42b-74ecc24d8c76.htm) | Creates a new UDPClassification with the given name and adds it to the collection. |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4e8ffaeb-9ba9-907f-94c2-52f3463e2eb4.htm) | Gets whether the collection contains the given UDPClassification by its name. |
|  | [Contains(UDPClassification)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/460d36bf-e361-4094-1cfa-83b381eff280.htm) | Gets whether the collection contains the given UDPClassification. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/50dd50bc-5919-8aae-778b-01bcacb926f7.htm) | Implement the method declared in the IEnumerable<T> interface. This method returns an enumerator that can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/06079ad5-c9bf-7bc5-8106-4a626d8e72d4.htm) | Implements the method declaredd in the IEnumerable interface. This method returns an enumerator that can be used to enumerate this collection. |
|  | [GetPointUDPClassifications](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4fb054e3-7b9a-7c4c-2fff-22c7d46260eb.htm) |  |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/28c2dcf0-17db-955e-36a7-7b2fb9052f74.htm) | Removes a UDPClassification from the collection by name. |
|  | [Remove(UDPClassification)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/be35bc40-9fe8-bf6d-cde8-5951243a0f5b.htm) | Removes the specified UDPClassification from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
