The base class for all style objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              Autodesk.Civil.DatabaseServices.StylesStyleBase\
                [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class StyleBase : DBObject
```

#### VB

```
Public Class StyleBase
	Inherits DBObject
```

#### C++

```
public ref class StyleBase : public DBObject
```

The StyleBase type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Overrides [DBObjectName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5c5690ac-8373-64e2-d70e-2f2c8e729eb8.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling. |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing. |
|  | [ExportTo(ObjectIdCollection, Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/22d2c364-4ea0-1bac-43e9-96ca780a2371.htm) | Exports a collection of style ids to another drawing. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              Autodesk.Civil.DatabaseServices.StylesStyleBase\
                [Autodesk.Civil.DatabaseServices.StylesAlignmentDesignCheckSet](AlignmentDesignCheckSet.md)\
                [Autodesk.Civil.DatabaseServices.StylesAlignmentStyle](AlignmentStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesAssemblyStyle](AssemblyStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesBandSetStyle](BandSetStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesBandStyle](BandStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesBaseLabelSetStyle](BaseLabelSetStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesBuildingSiteStyle](BuildingSiteStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesCantViewStyle](CantViewStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesCatchmentStyle](CatchmentStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesCodeSetStyle](CodeSetStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesCorridorStyle](CorridorStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesFeatureLineStyle](FeatureLineStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesGradingCriteria](GradingCriteria.md)\
                [Autodesk.Civil.DatabaseServices.StylesGradingCriteriaSet](GradingCriteriaSet.md)\
                [Autodesk.Civil.DatabaseServices.StylesGradingStyle](GradingStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesGroupPlotStyle](GroupPlotStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesInterferenceStyle](InterferenceStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesIntersectionStyle](IntersectionStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesLabelStyle](LabelStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesLabelStyleComponent](LabelStyleComponent.md)\
                [Autodesk.Civil.DatabaseServices.StylesMarkerStyleBase](MarkerStyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesMassHaulLineStyle](MassHaulLineStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesMassHaulViewStyle](MassHaulViewStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesMatchLineStyle](MatchLineStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesNetworkRuleSetStyle](NetworkRuleSetStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesParcelStyle](ParcelStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesPartsList](PartsList.md)\
                [Autodesk.Civil.DatabaseServices.StylesPipeStyle](PipeStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesPointCloudStyle](PointCloudStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesPressureAppurtenanceStyle](PressureAppurtenanceStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesPressureFittingStyle](PressureFittingStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesPressurePartList](PressurePartList.md)\
                [Autodesk.Civil.DatabaseServices.StylesPressurePipeStyle](PressurePipeStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesProfileStyle](ProfileStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesProfileViewStyle](ProfileViewStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesProjectionStyle](ProjectionStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesQuantityTakeoffCriteria](QuantityTakeoffCriteria.md)\
                [Autodesk.Civil.DatabaseServices.StylesSampleLineStyle](SampleLineStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSectionStyle](SectionStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSectionViewStyle](SectionViewStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSheetStyle](SheetStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSlopePatternStyle](SlopePatternStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesStructureStyle](StructureStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSubassemblySubentityStyle](SubassemblySubentityStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSuperelevationViewStyle](SuperelevationViewStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSurfaceStyle](SurfaceStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSurveyFigureStyle](SurveyFigureStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesSurveyNetworkStyle](SurveyNetworkStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesTableStyle](TableStyle.md)\
                [Autodesk.Civil.DatabaseServices.StylesViewFrameStyle](ViewFrameStyle.md)\
