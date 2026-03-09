The base class for TinSurface data objects, such as TinSurfaceVertex and TinSurfaceTriangle.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesTinSurfaceObject\
    [Autodesk.Civil.DatabaseServicesTinSurfaceEdge](TinSurfaceEdge.md)\
    [Autodesk.Civil.DatabaseServicesTinSurfaceTriangle](TinSurfaceTriangle.md)\
    [Autodesk.Civil.DatabaseServicesTinSurfaceVertex](TinSurfaceVertex.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public abstract class TinSurfaceObject : IDisposable
```

#### VB

```
Public MustInherit Class TinSurfaceObject
	Implements IDisposable
```

#### C++

```
public ref class TinSurfaceObject abstract : IDisposable
```

The TinSurfaceObject type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [IsValid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1ce3738b-c8b4-05c6-5c72-56563f6b13f1.htm) | Gets whether the object is valid. |
|  | [Surface](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3108a204-8423-9bd1-3148-bb1962d15554.htm) | Gets the parent Surface to which the object belongs. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2a8009f8-6def-99ba-68b2-f53c9b727d36.htm) | Releases all resources used by the TinSurfaceObject |
|  | [Equals](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c2daac36-0c54-9292-0919-b8e217730737.htm) | (Overrides ObjectEquals(Object)) |
|  | [GetHashCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a16ba36-5865-02c0-2638-59682507d96b.htm) | (Overrides ObjectGetHashCode) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
