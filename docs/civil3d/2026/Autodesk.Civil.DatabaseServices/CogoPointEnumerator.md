The CogoPointEnumerator class is used to enumerate a CogoPointCollection.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesCogoPointEnumerator\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class CogoPointEnumerator : IEnumerator<ObjectId>
```

#### VB

```
Public NotInheritable Class CogoPointEnumerator
	Implements IEnumerator(Of ObjectId)
```

#### C++

```
public ref class CogoPointEnumerator sealed : IEnumerator<ObjectId>
```

The CogoPointEnumerator type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Current](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c364cd6-0856-40af-82b9-40289bbbc5bb.htm) | Gets the ObjectId of the current CogoPoint in the collection. |
|  | [CurrentObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d6fb713-3773-2e76-c7b0-dddf7bef9464.htm) | Gets the current element in the collection. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/697ad1d1-81e3-ac8d-d5a8-4208b20033af.htm) | Releases all resources used by the CogoPointEnumerator |
|  | [MoveNext](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6006c0e-d332-5b64-d082-2ac03bbf837d.htm) | Advances the enumerator to the next element of the collection. |
|  | [Reset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efe2cd2-cd1c-8dc1-dc00-8941220a82dc.htm) | Sets the enumerator to its initial position, which is before the first element in the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
