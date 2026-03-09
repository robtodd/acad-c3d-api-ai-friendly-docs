The PolylineOptions class.
This class specifies the options for creating an Alignment using a polyline.

## Inheritance Hierarchy

SystemObject\
  SystemValueType\
    Autodesk.Civil.DatabaseServicesPolylineOptions\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public struct PolylineOptions : IEquatable<PolylineOptions>
```

#### VB

```
Public Structure PolylineOptions
	Implements IEquatable(Of PolylineOptions)
```

#### C++

```
public value class PolylineOptions : IEquatable<PolylineOptions>
```

The PolylineOptions type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AddCurvesBetweenTangents](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/adff7f92-4c7c-e796-c677-a1f46442366f.htm) | Specifies whether to add curves between tangents. |
|  | [EraseExistingEntities](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/993b9212-5723-6993-fe08-d97aef3ef506.htm) | Specifies whether to erase the polyline after the Alignment is created. |
|  | [PlineId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ebd78327-b323-ffe9-a9b3-9750ec1d2311.htm) | Specifies the objectId of the polyline. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Equals(Object)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ff664a83-01de-3b59-1c65-54fe07d25fc4.htm) | Compares a PolylineOptions object with a System::Object, returns true if they are equal. (Overrides ValueTypeEquals(Object)) |
|  | [Equals(PolylineOptions)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c90a0c2a-4e12-0bee-b4b6-5ede1e50a481.htm) | Compares two PolylineOptions objects, returns true if they are equal. |
|  | [GetHashCode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e268078b-53f5-4a91-a5a3-5d551a1c1ce5.htm) | Gets a hash code for the PolylineOptions object. (Overrides ValueTypeGetHashCode) |

## Operators

|  | Name | Description |
| --- | --- | --- |
|  | [Equality(PolylineOptions, PolylineOptions)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7234cc7a-e801-1eac-567f-7965901fe0cb.htm) | Compares two PolylineOptions objects, returns true if they are equal. |
|  | [Inequality(PolylineOptions, PolylineOptions)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/77da999f-6537-23b0-efdb-d90bbbf4dc54.htm) | Compares two PolylineOptions objects, returns true if they are not equal. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
